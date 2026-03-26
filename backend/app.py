from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Create DB
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Tasks table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT,
        hours INTEGER
    )
    """)

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


# Add task
@app.route('/add', methods=['POST'])
def add_task():
    data = request.json
    task = data['task']
    hours = data['hours']

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (task, hours) VALUES (?, ?)", (task, hours))
    conn.commit()
    conn.close()

    return jsonify({"message": "Task added!"})

# Get tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    return jsonify(rows)

@app.route('/signup', methods=['POST'])
def signup():
    data = request.json
    username = data['username']
    password = data['password']

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

    return jsonify({"message": "User created"})


@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data['username']
    password = data['password']

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login success"})
    else:
        return jsonify({"message": "Invalid credentials"})

# AI Recommendation
@app.route('/recommend', methods=['GET'])
def recommend():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT task, hours FROM tasks")
    tasks = cursor.fetchall()
    conn.close()

    schedule = []
    start_time = 9

    for task in tasks:
        name, hrs = task
        end_time = start_time + hrs
        schedule.append(f"{name}: {start_time}:00 - {end_time}:00")
        start_time = end_time + 1

    return jsonify({"schedule": schedule})

@app.route('/progress', methods=['GET'])
def progress():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(hours) FROM tasks")
    total = cursor.fetchone()[0]
    conn.close()

    return jsonify({"total_hours": total if total else 0})


# ✅ HOME ROUTE (OUTSIDE)
@app.route('/')
def home():
    return "✅ Backend is working!"


if __name__ == "__main__":
    app.run(debug=True)


   
