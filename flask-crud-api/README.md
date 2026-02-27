# Flask CRUD API - Student Management System

A RESTful API built with Flask that implements full CRUD (Create, Read, Update, Delete) operations for managing student records using SQLite database.

## Features

✅ **Complete CRUD Operations** - Create, Read, Update, and Delete student records  
✅ **SQLite Database** - Persistent data storage with automatic table creation  
✅ **Error Handling** - Comprehensive error messages and HTTP status codes  
✅ **JSON API** - Standard JSON request/response format  
✅ **Data Validation** - Input validation for all endpoints  
✅ **Unique Constraints** - Email uniqueness enforcement  

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Navigate to the project directory:**
   ```bash
   cd flask-crud-api
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the API:**
   - Server URL: `http://127.0.0.1:5000`
   - Health check: `http://127.0.0.1:5000/`

## Database Schema

The application uses SQLite with the following table structure:

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    age INTEGER NOT NULL
)
```

### Fields:
- **id**: Unique student identifier (auto-generated)
- **name**: Student's full name (required)
- **email**: Student's email address (required, must be unique)
- **age**: Student's age (required)

## API Endpoints

### 1. Health Check
Returns API status.

**Endpoint:**
```
GET /
```

**Response (200 OK):**
```json
{
    "message": "Flask CRUD API is running successfully",
    "status": "online"
}
```

---

### 2. Create a New Student
Add a new student to the database.

**Endpoint:**
```
POST /students
```

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "age": 20
}
```

**Success Response (201 Created):**
```json
{
    "message": "Student created successfully"
}
```

**Error Responses:**
- **400 Bad Request** - Missing required fields
- **409 Conflict** - Email already exists

---

### 3. Get All Students
Retrieve all students from the database.

**Endpoint:**
```
GET /students
```

**Success Response (200 OK):**
```json
[
    {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "age": 20
    },
    {
        "id": 2,
        "name": "Jane Smith",
        "email": "jane@example.com",
        "age": 21
    }
]
```

---

### 4. Get a Specific Student
Retrieve details of a single student by ID.

**Endpoint:**
```
GET /students/<id>
```

**Example:**
```
GET /students/1
```

**Success Response (200 OK):**
```json
{
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "age": 20
}
```

**Error Response (404 Not Found):**
```json
{
    "error": "Student not found"
}
```

---

### 5. Update a Student
Update an existing student's information.

**Endpoint:**
```
PUT /students/<id>
```

**Example:**
```
PUT /students/1
```

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "name": "John Updated",
    "email": "john.updated@example.com",
    "age": 21
}
```

**Success Response (200 OK):**
```json
{
    "message": "Student updated successfully"
}
```

**Error Responses:**
- **400 Bad Request** - Missing required fields
- **404 Not Found** - Student doesn't exist
- **409 Conflict** - Email already exists

---

### 6. Delete a Student
Remove a student from the database.

**Endpoint:**
```
DELETE /students/<id>
```

**Example:**
```
DELETE /students/1
```

**Success Response (200 OK):**
```json
{
    "message": "Student deleted successfully"
}
```

**Error Response (404 Not Found):**
```json
{
    "error": "Student not found"
}
```

---

## Testing the API

### Using cURL

#### Create a student:
```bash
curl -X POST http://127.0.0.1:5000/students \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","age":20}'
```

#### Get all students:
```bash
curl http://127.0.0.1:5000/students
```

#### Get a specific student:
```bash
curl http://127.0.0.1:5000/students/1
```

#### Update a student:
```bash
curl -X PUT http://127.0.0.1:5000/students/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"John Updated","email":"john.updated@example.com","age":21}'
```

#### Delete a student:
```bash
curl -X DELETE http://127.0.0.1:5000/students/1
```

---

### Using Postman

1. **Import/Create Requests:**
   - Click "New" → "HTTP Request"
   - Set method (GET, POST, PUT, DELETE)
   - Enter URL: `http://127.0.0.1:5000/students` (add `/1` for specific operations)

2. **For POST/PUT Requests:**
   - Go to **Body** tab
   - Select **raw** → **JSON**
   - Paste your JSON data

3. **Send Request** and review response

---

### Using Python Requests Library

```python
import requests

BASE_URL = "http://127.0.0.1:5000"

# Create a student
response = requests.post(f"{BASE_URL}/students", json={
    "name": "Bob Smith",
    "email": "bob@example.com",
    "age": 22
})
print(response.json())

# Get all students
response = requests.get(f"{BASE_URL}/students")
print(response.json())

# Get a specific student
response = requests.get(f"{BASE_URL}/students/1")
print(response.json())

# Update a student
response = requests.put(f"{BASE_URL}/students/1", json={
    "name": "Bob Updated",
    "email": "bob.updated@example.com",
    "age": 23
})
print(response.json())

# Delete a student
response = requests.delete(f"{BASE_URL}/students/1")
print(response.json())
```

---

## HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource successfully created |
| 400 | Bad Request - Invalid input or missing fields |
| 404 | Not Found - Resource doesn't exist |
| 409 | Conflict - Email already exists |
| 500 | Internal Server Error - Server error |

---

## Project Structure

```
flask-crud-api/
├── app.py                 # Main Flask application with all endpoints
├── database.db           # SQLite database file (auto-created)
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

---

## Error Handling

The API includes comprehensive error handling for:
- **Validation Errors** - Returns 400 if required fields are missing
- **Not Found Errors** - Returns 404 if student ID doesn't exist
- **Duplicate Email** - Returns 409 if email already exists
- **Malformed JSON** - Returns 400 for invalid JSON requests

---

## Development & Production

### Development Mode
The application runs with `debug=True` which enables:
- Automatic code reloading
- Detailed error messages
- Interactive debugger

### Production Deployment
For production, consider:
- Changing `debug=False`
- Using a WSGI server (Gunicorn, uWSGI, etc.)
- Setup environment-based configuration
- Implement HTTPS/SSL certificates
- Add proper logging

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Address already in use" | Port 5000 is occupied. Kill other processes or change port in app.py |
| "ModuleNotFoundError: No module named 'flask'" | Run `pip install -r requirements.txt` |
| "Database is locked" | Close other connections or restart the application |

---

## Support

For issues, verify:
1. All dependencies installed: `pip install -r requirements.txt`
2. Flask app running: `python app.py`
3. JSON format is correct in requests
4. Database file has proper permissions