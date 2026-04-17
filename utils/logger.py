# utils/logger.py
import datetime
import os

def log_message(msg):
    current_time = datetime.datetime.now()
    time_string = current_time.strftime("%Y-%m-%d %H:%M:%S")
    os.makedirs("logs", exist_ok=True)
    with open("logs/app_log.txt", "a") as log_file:
        log_file.write(f"[{time_string}] {msg}\n")
    print(f"[{time_string}] {msg}")
