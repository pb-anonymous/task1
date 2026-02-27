from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            age INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json()

    if not data or not data.get('name') or not data.get('email') or not data.get('age'):
        return jsonify({"error": "All fields are required"}), 400
    if not isinstance(data.get('age'), int) or data['age'] <= 0:
        return jsonify({"error": "Age must be a positive number"}), 400

    try:
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO students (name, email, age) VALUES (?, ?, ?)",
            (data['name'], data['email'], data['age'])
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Student created successfully"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409

@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()

    return jsonify([dict(student) for student in students]), 200

@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()
    conn.close()

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(student)), 200

@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()

    if not data or not data.get('name') or not data.get('email') or not data.get('age'):
        return jsonify({"error": "All fields are required"}), 400

    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()

    if student is None:
        conn.close()
        return jsonify({"error": "Student not found"}), 404

    try:
        conn.execute(
            "UPDATE students SET name=?, email=?, age=? WHERE id=?",
            (data['name'], data['email'], data['age'], id)
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Student updated successfully"}), 200
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({"error": "Email already exists"}), 409

@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()

    if student is None:
        conn.close()
        return jsonify({"error": "Student not found"}), 404

    conn.execute("DELETE FROM students WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Student deleted successfully"}), 200

@app.route('/')
def home():
    return jsonify({"message": "Flask CRUD API is running successfully", "status": "online"}), 200

if __name__ == '__main__':
    create_table()
    app.run(host='127.0.0.1', port=5000, debug=True)

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500
