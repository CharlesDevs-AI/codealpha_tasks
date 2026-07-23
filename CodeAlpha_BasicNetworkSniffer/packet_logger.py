import os

LOG_FILE = "logs/packets.log"

os.makedirs("logs", exist_ok=True)


def save_log(message):
    with open(LOG_FILE, "a") as file:
        file.write(message + "\n")