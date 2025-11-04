users = {
    "alice": "admin",
    "bob": "user"
}

# Simulated login
username = input("Enter username (alice or bob): ")

if username in users:
    role = users[username]
    print(f"Welcome, {username}! Your role is '{role}'.")
else:
    print("Invalid username.")
    exit()

# Protected actions
def view_admin_dashboard():
    print("Access granted: You are viewing the admin dashboard.")

def view_user_profile():
    print("Access granted: You are viewing your user profile.")

# Access control simulation
if role == "admin":
    view_admin_dashboard()
elif role == "user":
    view_user_profile()
else:
    print("Access denied.")

"""
Explanation:
This script shows the idea of 'Confidentiality' from the CIA triad.
Confidentiality means keeping information safe from people who shouldn’t see it.
In this example, only the admin can access the admin dashboard,
and normal users can only view their own profile area.
It’s a simple way to show how access control helps protect sensitive parts of a system.
"""
