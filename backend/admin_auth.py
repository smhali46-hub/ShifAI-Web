from dotenv import load_dotenv
import os

load_dotenv()

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

def admin_login():

    username = input("Username: ")
    password = input("Password: ")

    return (
        username == ADMIN_USERNAME and
        password == ADMIN_PASSWORD
    )