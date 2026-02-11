import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Test the OpenAI API connection directly
def test_openai_connection():
    api_key = os.getenv("OPENAI_API_KEY")
    print(f"API Key loaded: {'Yes' if api_key else 'No'}")
    
    if not api_key:
        print("ERROR: OPENAI_API_KEY environment variable not set")
        print("Current working directory:", os.getcwd())
        print("Environment variables:", dict(os.environ))
        return False
    
    try:
        client = OpenAI(api_key=api_key)
        
        # Test with a simple request
        print("Testing OpenAI API connection...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'API connection successful' in 5 words"}],
            max_tokens=10
        )
        
        print(f"SUCCESS: {response.choices[0].message.content.strip()}")
        return True
        
    except Exception as e:
        print(f"ERROR connecting to OpenAI API: {e}")
        print(f"Error type: {type(e).__name__}")
        return False

if __name__ == "__main__":
    test_openai_connection()