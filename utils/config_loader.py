# utils/config_loader.py
import json

config_data = None

def load_config():
    global config_data
    try:
        with open("config/tasks.json", "r") as file:
            config_data = json.load(file)
            return True
    except FileNotFoundError:
        print("\n[x] config/tasks.json not found!")
        return False
    except json.JSONDecodeError:
        print("\n[x] Invalid JSON!")
        return False

def get_config():
    global config_data
    return config_data
