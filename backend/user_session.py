import os

def get_user():
    os.makedirs("users", exist_ok=True)

    name = input("Enter user name: ").strip()

    if name == "":
        name = "Default_User"

    safe_name = name.replace(" ", "_")
    file_path = f"users/{safe_name}.csv"

    print(f"Welcome {name} to ShifAI")
    return name, file_path