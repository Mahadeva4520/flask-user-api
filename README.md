# Flask User API
A simple REST API built with Flask to manage user data (Create, Read, Update, Delete). This project uses PowerShell (Invoke-RestMethod) to test all API endpoints.

## Full Instructions
1. Clone the repository and go into the project folder, then install dependencies and start the server:
```powershell
git clone https://github.com/Mahadeva4520/flask-user-api.git
cd flask-user-api
pip install -r requirements.txt
python app.py

## Notes
- This API uses an in-memory Python list, so all data will reset when the server restarts.  
- For a real-world app, you should connect it to a database like SQLite or MySQL.  
- Keep the Flask server running in one PowerShell window while testing in another.  
- You can open `http://127.0.0.1:5000` in your browser to see the home route message.

## Testing the API
Open a new PowerShell window and run:
```powershell
# GET all users
Invoke-RestMethod -Uri "http://127.0.0.1:5000/users" -Method Get

# POST (Add a new user)
Invoke-RestMethod -Uri "http://127.0.0.1:5000/users" -Method Post -Body '{"name":"Alice","age":23}' -ContentType "application/json"

# PUT (Update a user)
Invoke-RestMethod -Uri "http://127.0.0.1:5000/users/0" -Method Put -Body '{"name":"Alice Updated","age":24}' -ContentType "application/json"

# DELETE (Remove a user)
Invoke-RestMethod -Uri "http://127.0.0.1:5000/users/0" -Method Delete



