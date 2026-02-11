"""
AI Agent Service for Todo Management
Supports OpenAI, Google Gemini, and Anthropic Claude APIs to manage tasks using function calling
"""
import os
import sys
from typing import List, Dict, Any
from pydantic import BaseModel
import json

# Add the parent directory to the path to import from database
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlmodel import Session, select
from database.session import engine
from database.models import Task


class ToolCallResult(BaseModel):
    tool_name: str
    result: dict


class AgentService:
    def __init__(self):
        # Initialize OpenAI, Google Gemini, and Anthropic Claude clients
        self.openai_client = None
        self.gemini_model = None
        self.anthropic_client = None
        
        # Check if API keys exist before attempting to initialize clients
        openai_api_key = os.getenv("OPENAI_API_KEY")
        google_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        anthropic_api_key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("CLAUDE_API_KEY")
        
        # Validate API keys before initialization
        valid_openai_key = openai_api_key and openai_api_key.startswith("sk-") and len(openai_api_key) > 20
        valid_google_key = google_api_key and google_api_key.startswith("AIza") and len(google_api_key) > 10
        valid_anthropic_key = anthropic_api_key and anthropic_api_key.startswith("sk-ant-") and len(anthropic_api_key) > 20
        
        # Only initialize OpenAI client if a valid key exists
        if valid_openai_key:
            try:
                from openai import OpenAI
                self.openai_client = OpenAI(api_key=openai_api_key)
                print("OpenAI client initialized successfully.")
            except ImportError:
                print("Warning: OpenAI package not found. OpenAI will not be available.")
            except Exception as e:
                print(f"Warning: Error initializing OpenAI: {e}")
        else:
            print("OpenAI API key not found or invalid. OpenAI will not be available.")
        
        # Only initialize Google Gemini client if a valid key exists
        if valid_google_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=google_api_key)
                self.gemini_model = genai.GenerativeModel('gemini-pro')
                print("Google Gemini client initialized successfully.")
            except ImportError:
                print("Warning: google-generativeai package not found. Google Gemini will not be available.")
            except Exception as e:
                print(f"Warning: Error initializing Google Gemini: {e}")
        else:
            print("Google API key not found or invalid. Google Gemini will not be available.")
        
        # Only initialize Anthropic Claude client if a valid key exists
        if valid_anthropic_key:
            try:
                import anthropic
                self.anthropic_client = anthropic.Anthropic(api_key=anthropic_api_key)
                print("Anthropic Claude client initialized successfully.")
            except ImportError:
                print("Warning: anthropic package not found. Anthropic Claude will not be available.")
            except Exception as e:
                print(f"Warning: Error initializing Anthropic Claude: {e}")
        else:
            print("Anthropic API key not found or invalid. Claude will not be available.")

        # Define the available functions/tools that the AI can call
        self.functions = [
            {
                "name": "add_task",
                "description": "Create a new task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user ID"},
                        "title": {"type": "string", "description": "Title of the task"},
                        "description": {"type": "string", "description": "Detailed description of the task"}
                    },
                    "required": ["user_id", "title"]
                }
            },
            {
                "name": "list_tasks",
                "description": "Retrieve tasks with optional filtering",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user ID"},
                        "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status"}
                    },
                    "required": ["user_id"]
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as complete",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user ID"},
                        "task_id": {"type": "integer", "description": "ID of the task to mark as complete"}
                    },
                    "required": ["user_id", "task_id"]
                }
            },
            {
                "name": "delete_task",
                "description": "Remove a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user ID"},
                        "task_id": {"type": "integer", "description": "ID of the task to delete"}
                    },
                    "required": ["user_id", "task_id"]
                }
            },
            {
                "name": "update_task",
                "description": "Update task details",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user ID"},
                        "task_id": {"type": "integer", "description": "ID of the task to update"},
                        "title": {"type": "string", "description": "New title for the task"},
                        "description": {"type": "string", "description": "New description for the task"}
                    },
                    "required": ["user_id", "task_id"]
                }
            }
        ]

    def process_message(self, user_id: str, message: str, conversation_history: List[Dict[str, str]]) -> tuple[str, List[ToolCallResult]]:
        """
        Process a user message and return the AI response along with any tool calls made.
        """
        # Check if we have any valid API keys configured
        has_valid_openai = self.openai_client is not None
        has_valid_claude = self.anthropic_client is not None
        has_valid_gemini = self.gemini_model is not None
        
        # If no services are available, use mock processing immediately to avoid delays
        if not (has_valid_openai or has_valid_claude or has_valid_gemini):
            return self._mock_process_message(user_id, message, conversation_history)
        
        # Try to use available AI service (prefer OpenAI, then Claude, then Gemini, then mock)
        if has_valid_openai:
            try:
                return self._process_with_openai(user_id, message, conversation_history)
            except Exception as e:
                print(f"OpenAI failed: {e}, trying next service")
        
        if has_valid_claude:
            try:
                return self._process_with_claude(user_id, message, conversation_history)
            except Exception as e:
                print(f"Claude failed: {e}, trying next service")
        
        if has_valid_gemini:
            try:
                return self._process_with_gemini(user_id, message, conversation_history)
            except Exception as e:
                print(f"Gemini failed: {e}, using mock processing")
        
        # If all services fail, use mock processing
        return self._mock_process_message(user_id, message, conversation_history)

    def _process_with_claude(self, user_id: str, message: str, conversation_history: List[Dict[str, str]]) -> tuple[str, List[ToolCallResult]]:
        """
        Process message using Anthropic Claude API
        """
        try:
            # Build the conversation context for Claude
            messages = []
            
            # Add conversation history
            for msg in conversation_history:
                role = msg["role"]
                if role == "user":
                    messages.append({"role": "user", "content": msg["content"]})
                else:
                    messages.append({"role": "assistant", "content": msg["content"]})
            
            # Add the current user message
            messages.append({"role": "user", "content": message})
            
            # Create a system prompt for Claude
            system_prompt = "You are a helpful assistant that manages tasks. When the user asks to add, list, complete, delete, or update tasks, identify the appropriate function and parameters. Respond with the function name and arguments in JSON format."
            
            # Call Claude API
            response = self.anthropic_client.messages.create(
                model="claude-3-haiku-20240307",  # Using Claude 3 Haiku which is faster and cheaper
                max_tokens=1000,
                temperature=0.1,
                system=system_prompt,
                messages=messages
            )
            
            # Extract the response text
            response_text = response.content[0].text if response.content else ""
            
            # Try to detect if this is a function call by looking for JSON-like structures
            import re
            # Look for JSON objects that might represent function calls
            json_matches = re.findall(r'\{[^{}]*\}', response_text)
            
            for match in json_matches:
                try:
                    potential_call = json.loads(match)
                    # Check if it looks like a function call with expected structure
                    if "name" in potential_call or "function" in potential_call:
                        # This might be a function call
                        func_name = potential_call.get("name") or potential_call.get("function")
                        
                        if func_name in [f["name"] for f in self.functions]:
                            # Execute the function
                            args = potential_call.get("arguments", potential_call.get("args", {}))
                            
                            # Add user_id if not present
                            if "user_id" not in args:
                                args["user_id"] = user_id
                            
                            if func_name == "add_task":
                                result = self.execute_add_task(args)
                            elif func_name == "list_tasks":
                                result = self.execute_list_tasks(args)
                            elif func_name == "complete_task":
                                result = self.execute_complete_task(args)
                            elif func_name == "delete_task":
                                result = self.execute_delete_task(args)
                            elif func_name == "update_task":
                                result = self.execute_update_task(args)
                            else:
                                result = {"error": f"Unknown function: {func_name}"}
                            
                            tool_call_result = ToolCallResult(tool_name=func_name, result=result)
                            
                            # Generate a user-friendly response using Claude again
                            if "error" not in result:
                                follow_up_messages = messages + [
                                    {"role": "assistant", "content": match},
                                    {"role": "user", "content": f"The function {func_name} was executed successfully with result: {json.dumps(result)}. Generate a friendly response for the user."}
                                ]
                                
                                follow_up_response = self.anthropic_client.messages.create(
                                    model="claude-3-haiku-20240307",
                                    max_tokens=500,
                                    temperature=0.1,
                                    system="You are a helpful assistant. Respond to the user based on the function execution result.",
                                    messages=follow_up_messages
                                )
                                
                                return follow_up_response.content[0].text if follow_up_response.content else "Operation completed successfully.", [tool_call_result]
                            else:
                                return f"Sorry, there was an error: {result.get('error', 'Unknown error')}", [tool_call_result]
                except json.JSONDecodeError:
                    continue  # Not valid JSON, continue looking
            
            # If no function call was detected, return the raw response
            return response_text, []
            
        except Exception as e:
            print(f"Claude API error: {e}. Falling back to other services or mock processing.")
            # Try other services in order
            if self.gemini_model:
                return self._process_with_gemini(user_id, message, conversation_history)
            else:
                return self._mock_process_message(user_id, message, conversation_history)

    def _process_with_openai(self, user_id: str, message: str, conversation_history: List[Dict[str, str]]) -> tuple[str, List[ToolCallResult]]:
        """
        Process message using OpenAI API
        """
        # Prepare the messages for the AI
        formatted_messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant that manages tasks. Use the provided functions to add, list, complete, delete, or update tasks. Always respond in a friendly way and confirm actions taken."
            }
        ]

        # Add conversation history
        for msg in conversation_history:
            formatted_messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })

        # Add the current user message
        formatted_messages.append({
            "role": "user",
            "content": message
        })

        # Call the OpenAI API with function calling
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",  # Or gpt-4 if available
                messages=formatted_messages,
                functions=self.functions,
                function_call="auto",  # Auto-determine which function to call
            )

            # Process the response
            message_response = response.choices[0].message

            # Check if the model wants to call a function
            if message_response.function_call:
                # Execute the function call
                function_name = message_response.function_call.name
                function_args = json.loads(message_response.function_call.arguments)

                # Add the user_id to the function args if not present
                if "user_id" not in function_args:
                    function_args["user_id"] = user_id

                # Execute the appropriate function
                if function_name == "add_task":
                    result = self.execute_add_task(function_args)
                elif function_name == "list_tasks":
                    result = self.execute_list_tasks(function_args)
                elif function_name == "complete_task":
                    result = self.execute_complete_task(function_args)
                elif function_name == "delete_task":
                    result = self.execute_delete_task(function_args)
                elif function_name == "update_task":
                    result = self.execute_update_task(function_args)
                else:
                    result = {"error": f"Unknown function: {function_name}"}

                # Prepare the tool call result
                tool_call_result = ToolCallResult(tool_name=function_name, result=result)
                tool_calls = [tool_call_result]

                # Get a final response from the AI based on the function result
                second_response = self.openai_client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        *formatted_messages,
                        {
                            "role": "function",
                            "name": function_name,
                            "content": json.dumps(result),
                        }
                    ],
                )
                final_response = second_response.choices[0].message.content
            else:
                # No function was called, just return the AI's response
                final_response = message_response.content or "I received your message."
                tool_calls = []

        except Exception as e:
            # Check if it's a quota/rate limit error from OpenAI
            error_str = str(e)
            if "quota" in error_str.lower() or "billing" in error_str.lower() or "exceeded" in error_str.lower() or "429" in error_str:
                print(f"OpenAI API issue detected: {error_str}. Falling back to Gemini or mock processing.")
                # Try Gemini if available, otherwise use mock
                if self.gemini_model:
                    return self._process_with_gemini(user_id, message, conversation_history)
                else:
                    return self._mock_process_message(user_id, message, conversation_history)
            else:
                # Handle other errors normally
                final_response = f"Sorry, I encountered an error processing your request: {str(e)}"
                tool_calls = []

        return final_response, tool_calls

    def _process_with_gemini(self, user_id: str, message: str, conversation_history: List[Dict[str, str]]) -> tuple[str, List[ToolCallResult]]:
        """
        Process message using Google Gemini API
        """
        try:
            # Create a prompt that guides Gemini to identify and call functions
            system_prompt = "You are a helpful assistant that manages tasks. When the user asks to add, list, complete, delete, or update tasks, identify the appropriate function and parameters. Respond with the function name and arguments in JSON format."
            
            # Build conversation context
            context_parts = [system_prompt]
            
            for msg in conversation_history:
                role = "User" if msg["role"] == "user" else "Assistant"
                context_parts.append(f"{role}: {msg['content']}")
            
            context_parts.append(f"User: {message}")
            context_parts.append("Assistant: Please respond with the appropriate function and arguments in JSON format if this is a task management request, otherwise respond normally.")
            
            full_prompt = "\n".join(context_parts)
            
            # Generate content using Gemini
            response = self.gemini_model.generate_content(full_prompt)
            
            # Parse the response to see if it contains function call information
            response_text = response.text
            
            # Try to detect if this is a function call by looking for JSON-like structures
            import re
            # Look for JSON objects that might represent function calls
            json_matches = re.findall(r'\{[^{}]*\}', response_text)
            
            for match in json_matches:
                try:
                    potential_call = json.loads(match)
                    # Check if it looks like a function call with expected structure
                    if "name" in potential_call or "function" in potential_call:
                        # This might be a function call
                        func_name = potential_call.get("name") or potential_call.get("function")
                        
                        if func_name in [f["name"] for f in self.functions]:
                            # Execute the function
                            args = potential_call.get("arguments", potential_call.get("args", {}))
                            
                            # Add user_id if not present
                            if "user_id" not in args:
                                args["user_id"] = user_id
                            
                            if func_name == "add_task":
                                result = self.execute_add_task(args)
                            elif func_name == "list_tasks":
                                result = self.execute_list_tasks(args)
                            elif func_name == "complete_task":
                                result = self.execute_complete_task(args)
                            elif func_name == "delete_task":
                                result = self.execute_delete_task(args)
                            elif func_name == "update_task":
                                result = self.execute_update_task(args)
                            else:
                                result = {"error": f"Unknown function: {func_name}"}
                            
                            tool_call_result = ToolCallResult(tool_name=func_name, result=result)
                            
                            # Generate a user-friendly response
                            if "error" not in result:
                                follow_up_response = self.gemini_model.generate_content(
                                    f"The function {func_name} was executed successfully with result: {json.dumps(result)}. Generate a friendly response for the user."
                                )
                                return follow_up_response.text, [tool_call_result]
                            else:
                                return f"Sorry, there was an error: {result.get('error', 'Unknown error')}", [tool_call_result]
                except json.JSONDecodeError:
                    continue  # Not valid JSON, continue looking
            
            # If no function call was detected, return the raw response
            return response_text, []
            
        except Exception as e:
            print(f"Gemini API error: {e}. Falling back to mock processing.")
            return self._mock_process_message(user_id, message, conversation_history)

    def _mock_process_message(self, user_id: str, message: str, conversation_history: List[Dict[str, str]]) -> tuple[str, List[ToolCallResult]]:
        """
        Internal method to handle mock processing when no AI API is available
        """
        print(f"Mock processing: {message}")

        # Simple keyword detection for demo purposes
        lower_msg = message.lower()

        if any(word in lower_msg for word in ["add", "create", "remember", "new task"]):
            # Extract task title (simple extraction)
            import re
            match = re.search(r'(?:add|create|remember)\s+(?:a\s+)?(?:task\s+to|task|to)\s+(.+)', message, re.IGNORECASE)
            if match:
                title = match.group(1).strip()
            else:
                title = message.replace("add ", "").replace("create ", "").replace("remember ", "").strip()

            # Mock creating the task
            result = self.execute_add_task({"user_id": user_id, "title": title})

            response = f"I've added the task '{title}' for you."
            tool_call_result = ToolCallResult(tool_name="add_task", result=result)
            return response, [tool_call_result]

        elif any(word in lower_msg for word in ["show", "list", "see", "what"]):
            # Mock listing tasks
            result = self.execute_list_tasks({"user_id": user_id, "status": "all"})

            if result:
                task_list = "\n".join([f"- {task['id']}: {task['title']}" for task in result])
                response = f"Here are your tasks:\n{task_list}"
            else:
                response = "You don't have any tasks."

            tool_call_result = ToolCallResult(tool_name="list_tasks", result=result)
            return response, [tool_call_result]

        elif any(word in lower_msg for word in ["complete", "done", "finish", "mark"]):
            # Extract task ID (simple extraction)
            import re
            match = re.search(r'(\d+)', message)
            if match:
                task_id = int(match.group(1))
                result = self.execute_complete_task({"user_id": user_id, "task_id": task_id})

                response = f"I've marked task '{result['title']}' as completed."
                tool_call_result = ToolCallResult(tool_name="complete_task", result=result)
                return response, [tool_call_result]
            else:
                response = "I couldn't identify which task to complete. Please specify the task number."
                return response, []

        elif any(word in lower_msg for word in ["delete", "remove", "cancel"]):
            # Extract task ID (simple extraction)
            import re
            match = re.search(r'(\d+)', message)
            if match:
                task_id = int(match.group(1))
                result = self.execute_delete_task({"user_id": user_id, "task_id": task_id})

                response = f"I've deleted the task '{result['title']}'."
                tool_call_result = ToolCallResult(tool_name="delete_task", result=result)
                return response, [tool_call_result]
            else:
                response = "I couldn't identify which task to delete. Please specify the task number."
                return response, []

        elif any(word in lower_msg for word in ["change", "update", "rename", "modify"]):
            # Extract task ID and new title (simple extraction)
            import re
            id_match = re.search(r'(\d+)', message)
            title_match = re.search(r'(?:to|as)\s+(.+)', message, re.IGNORECASE)

            if id_match and title_match:
                task_id = int(id_match.group(1))
                new_title = title_match.group(1).strip()

                result = self.execute_update_task({"user_id": user_id, "task_id": task_id, "title": new_title})

                response = f"I've updated the task to '{result['title']}'."
                tool_call_result = ToolCallResult(tool_name="update_task", result=result)
                return response, [tool_call_result]
            else:
                response = "I couldn't identify which task to update or what to change it to."
                return response, []

        else:
            # Default response for unrecognized commands
            response = f"I understand you said: '{message}'. You can ask me to add, list, complete, delete, or update tasks."
            return response, []

    # Helper functions to execute the task operations
    def execute_add_task(self, args):
        """Execute the add_task function."""
        user_id = args["user_id"]
        title = args.get("title", "")
        description = args.get("description", "")

        with Session(engine) as session:
            # Convert user_id to int to match the database schema
            try:
                user_id_int = int(user_id)
            except ValueError:
                # Handle case where user_id is not a valid integer
                print(f"Error: Invalid user_id '{user_id}' - cannot convert to integer")
                return []
            
            try:
                task = Task(
                    user_id=user_id_int,
                    title=title,
                    description=description,
                    completed=False
                )
                session.add(task)
                session.commit()
                session.refresh(task)

                return {
                    "task_id": task.id,
                    "status": "created",
                    "title": task.title
                }
            except Exception as e:
                print(f"Database error in execute_add_task: {str(e)}")
                import traceback
                traceback.print_exc()
                return []

    def execute_list_tasks(self, args):
        """Execute the list_tasks function."""
        user_id = args["user_id"]
        status = args.get("status", "all")

        print(f"DEBUG: execute_list_tasks called with user_id={user_id}, status={status}")
        
        # Convert user_id to int to match the database schema
        try:
            user_id_int = int(user_id)
            print(f"DEBUG: Converted user_id '{user_id}' to integer {user_id_int}")
        except ValueError:
            # Handle case where user_id is not a valid integer
            # Return empty list since we can't find tasks for invalid user_id
            print(f"Error: Invalid user_id '{user_id}' - cannot convert to integer")
            return []
        
        try:
            print(f"DEBUG: About to create database session for user_id={user_id_int}")
            with Session(engine) as session:
                print(f"DEBUG: Created database session, building query for user_id={user_id_int}")
                
                query = select(Task).where(Task.user_id == user_id_int)

                if status == "pending":
                    query = query.where(Task.completed == False)
                elif status == "completed":
                    query = query.where(Task.completed == True)

                print(f"DEBUG: Built query: {query}")
                
                try:
                    tasks = session.exec(query).all()
                    print(f"DEBUG: Successfully executed query, found {len(tasks)} tasks")
                except Exception as query_error:
                    print(f"Query execution error: {str(query_error)}")
                    import traceback
                    traceback.print_exc()
                    return []
                
                try:
                    result = [{
                        "id": task.id,
                        "title": task.title,
                        "description": task.description or "",
                        "completed": task.completed
                    } for task in tasks]
                    
                    print(f"DEBUG: Successfully built result with {len(result)} tasks")
                    return result
                except Exception as build_error:
                    print(f"Result building error: {str(build_error)}")
                    import traceback
                    traceback.print_exc()
                    return []
        except Exception as e:
            print(f"Database session error in execute_list_tasks: {str(e)}")
            import traceback
            traceback.print_exc()
            return []

    def execute_complete_task(self, args):
        """Execute the complete_task function."""
        user_id = args["user_id"]
        task_id = args["task_id"]

        with Session(engine) as session:
            # Convert user_id to int to match the database schema
            try:
                user_id_int = int(user_id)
            except ValueError:
                # Handle case where user_id is not a valid integer
                return {"error": f"Invalid user_id: {user_id}", "task_id": task_id, "status": "error", "title": "Error"}
            
            task = session.get(Task, task_id)

            if not task or task.user_id != user_id_int:
                return {"error": "Task not found or unauthorized"}

            task.completed = True
            session.add(task)
            session.commit()
            session.refresh(task)

            return {
                "task_id": task.id,
                "status": "completed",
                "title": task.title
            }

    def execute_delete_task(self, args):
        """Execute the delete_task function."""
        user_id = args["user_id"]
        task_id = args["task_id"]

        with Session(engine) as session:
            # Convert user_id to int to match the database schema
            try:
                user_id_int = int(user_id)
            except ValueError:
                # Handle case where user_id is not a valid integer
                return {"error": f"Invalid user_id: {user_id}", "task_id": task_id, "status": "error", "title": "Error"}
            
            task = session.get(Task, task_id)

            if not task or task.user_id != user_id_int:
                return {"error": "Task not found or unauthorized"}

            title = task.title
            session.delete(task)
            session.commit()

            return {
                "task_id": task_id,
                "status": "deleted",
                "title": title
            }

    def execute_update_task(self, args):
        """Execute the update_task function."""
        user_id = args["user_id"]
        task_id = args["task_id"]
        new_title = args.get("title")
        new_description = args.get("description")

        with Session(engine) as session:
            # Convert user_id to int to match the database schema
            try:
                user_id_int = int(user_id)
            except ValueError:
                # Handle case where user_id is not a valid integer
                return {"error": f"Invalid user_id: {user_id}", "task_id": task_id, "status": "error", "title": "Error"}
            
            task = session.get(Task, task_id)

            if not task or task.user_id != user_id_int:
                return {"error": "Task not found or unauthorized"}

            if new_title is not None:
                task.title = new_title
            if new_description is not None:
                task.description = new_description

            session.add(task)
            session.commit()
            session.refresh(task)

            return {
                "task_id": task.id,
                "status": "updated",
                "title": task.title
            }


# Global instance of the agent service
agent_service = AgentService()