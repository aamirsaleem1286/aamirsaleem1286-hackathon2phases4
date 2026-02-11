// Frontend browser test - this would be run in browser console
console.log("Checking for access token in localStorage:");
const token = localStorage.getItem('access_token');
console.log("Token:", token);
console.log("Token exists:", !!token);
console.log("Token length:", token ? token.length : 0);

// Test if we can make an authenticated request
if (token) {
    fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
            message: 'test'
        })
    })
    .then(response => {
        console.log('Response status:', response.status);
        return response.text();
    })
    .then(text => {
        console.log('Response text:', text);
    })
    .catch(error => {
        console.error('Fetch error:', error);
    });
} else {
    console.log("No token found, please log in first");
}