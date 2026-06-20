from auth.auth_manager import login_user_web, get_logged_user, logout_user_auth

def login_user(username=None, password=None):
    if username and password:
        return login_user_web(username, password)

    return None, None

def get_current_user():
    user_name, user_file = get_logged_user()

    if user_name is None:
        return None, None

    return user_name, user_file

def logout_user():
    logout_user_auth()