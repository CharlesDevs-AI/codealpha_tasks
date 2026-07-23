import os
import subprocess
import getpass

print("=== Secure Login System ===")

VALID_USERNAME = os.getenv("APP_USERNAME", "admin")
VALID_PASSWORD = os.getenv("APP_PASSWORD")

username = input("Username: ")
password = getpass.getpass("Password: ")

if VALID_PASSWORD is None:
    print("Application password is not configured.")
elif username == VALID_USERNAME and password == VALID_PASSWORD:
    print("Login Successful!")
else:
    print("Invalid Username or Password!")

print("\nOnly the 'dir' command is allowed.")

command = input("Enter command: ").strip().lower()

if command == "dir":
    subprocess.run(["cmd", "/c", "dir"], check=True)
else:
    print("Command not allowed.")