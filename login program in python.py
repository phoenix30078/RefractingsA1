import haslib
import getpass

def hash_password(password):
    return haslib.sha256(password.encode()).headgest()

user = ("user1": hash_password("password1"), "password2": hash_password("Password2"))

def log():
    username = input("Enter your username: ")
    password = getpass.getpass("Enter your password: ")
    
    if username in users and users(username) == hash_password(password):
        print("login successful:")
        return True
else:
    print("Invalid credentials.")
    return False
# Example Login
login()
#

