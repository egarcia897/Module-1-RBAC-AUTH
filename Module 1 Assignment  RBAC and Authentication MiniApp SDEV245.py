"""Estela Garcia
Date: 11/2/2025
Assignment: Module 1: Assignment - RBAC and Authentication Mini-App 
Short Desc: Build a very basic app or script in any language that demonstrates 
the core ideas of authentication, roles, and access control. Code comment
explaining how app shows one part of CIA triad."""

"""CIA Triad - Confidentiality:
This script demonstrates Confidentiality by granting necessary access to the assigned users.
Admin has full system access while the User has limited access granted. Any non-users
will be denied access, with message, "Stranger danger! You shall not pass! User not found."
"""
users = {
    "Mr.Emily": "admin",
    "Andrew": "user"
}

#authentication function
def authenticate (username):
    if username in users: 
        print(f"Welcome {username}!")
        return users[username]
    else: 
        print("Stranger danger! You shall not pass! User not found.")
        return None

#admin only function authorization
def admin_function():
    print("Admin only: Full system access granted ")

#user only function authorization
def user_function():
    print("User only: Limited access granted")

#simulate user login
def main():
    username = input("Enter your username: ")
    user_role = authenticate(username)

#stop execution if failed authentication
    if not user_role:
        return 
    
# Role-based access 
    if user_role =="admin":
        admin_function()
    elif user_role == "user":
        user_function()

#Run script
if __name__  == "__main__":
    main()


