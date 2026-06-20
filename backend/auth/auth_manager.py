import os
import json
import hashlib

USERS_DB = "users_db.json"
SESSION_FILE = "current_user.txt"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    if not os.path.exists(USERS_DB):
        return {}
    with open(USERS_DB, "r") as file:
        return json.load(file)

def save_users(users):
    with open(USERS_DB, "w") as file:
        json.dump(users, file, indent=4)

def register_user_web(username, password):
    users = load_users()

    username = username.strip()
    password = password.strip()

    if username == "" or password == "":
        return False, "Username and password cannot be empty."

    if username in users:
        return False, "User already exists."

    users[username] = {
        "password": hash_password(password)
    }

    save_users(users)

    safe_name = username.replace(" ", "_")
    os.makedirs("users", exist_ok=True)
    open(f"users/{safe_name}.csv", "a").close()

    return True, "User registered successfully."

def login_user_web(username, password):
    users = load_users()

    username = username.strip()
    password = password.strip()

    if username not in users:
        return False, "User not found."

    if users[username]["password"] != hash_password(password):
        return False, "Incorrect password."

    with open(SESSION_FILE, "w") as file:
        file.write(username)

    return True, f"Login successful. Welcome {username}"

def get_logged_user():
    if not os.path.exists(SESSION_FILE):
        return None, None

    with open(SESSION_FILE, "r") as file:
        username = file.read().strip()

    if username == "":
        return None, None

    safe_name = username.replace(" ", "_")
    return username, f"users/{safe_name}.csv"

def logout_user_auth():
    if os.path.exists(SESSION_FILE):
        os.remove(SESSION_FILE)