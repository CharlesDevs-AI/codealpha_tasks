import os

print("=== Vulnerable Login System ===")

username = input("Username: ")
password = input("Password: ")

# Hardcoded credentials (Vulnerability)
if username == "admin" and password == "admin123":
    print("Login Successful!")
else:
    print("Invalid Username or Password!")

# Dangerous command execution (Vulnerability)
command = input("\nEnter a system command: ")
os.system(command)