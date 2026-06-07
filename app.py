from flask import Flask, request
import sqlite3
import subprocess
import hashlib
import pickle

app = Flask(__name__)

# Hardcoded secret
API_KEY = "SuperSecretAPIKey12345"

# Weak password hashing
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

@app.route("/login")
def login():
    username = request.args.get("username")
    password = request.args.get("password")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SQL Injection vulnerability
    query = (
        "SELECT * FROM users WHERE username='"
        + username
        + "' AND password='"
        + hash_password(password)
        + "'"
    )

    cursor.execute(query)
    result = cursor.fetchall()

    return str(result)

@app.route("/ping")
def ping():
    host = request.args.get("host")

    # Command Injection vulnerability
    output = subprocess.check_output(
        "ping -c 1 " + host,
        shell=True
    )

    return output

@app.route("/import")
def import_data():
    data = request.args.get("data")

    # Insecure deserialization
    obj = pickle.loads(bytes.fromhex(data))

    return str(obj)

if __name__ == "__main__":
    # Debug mode enabled
    app.run(debug=True)
