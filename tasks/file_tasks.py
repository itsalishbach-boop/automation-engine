# tasks/file_tasks.py
import os
import datetime
from utils.logger import log_message
from utils.email_sender import send_email

file_monitors = {}

def monitor_folder(folder_path, task):
    global file_monitors
    
    if not os.path.exists(folder_path):
        return
    
    if folder_path not in file_monitors:
        file_monitors[folder_path] = {}
        for filename in os.listdir(folder_path):
            filepath = os.path.join(folder_path, filename)
            if os.path.isfile(filepath):
                file_monitors[folder_path][filename] = {
                    'size': os.path.getsize(filepath),
                    'modified': os.path.getmtime(filepath)
                }
        log_message(f"Started monitoring: {folder_path}")
        return
    
    current_files = set(os.listdir(folder_path))
    previous_files = set(file_monitors[folder_path].keys())
    
    # New files
    new_files = current_files - previous_files
    for filename in new_files:
        filepath = os.path.join(folder_path, filename)
        if os.path.isfile(filepath):
            print(f"\n  📁 NEW FILE: {filename}")
            log_message(f"New file: {filepath}")
            send_email(f"New File: {filename}", 
                      f"File: {filename}\nFolder: {folder_path}\nTime: {datetime.datetime.now()}")
            file_monitors[folder_path][filename] = {
                'size': os.path.getsize(filepath),
                'modified': os.path.getmtime(filepath)
            }
    
    # Modified files
    for filename in current_files.intersection(previous_files):
        filepath = os.path.join(folder_path, filename)
        if os.path.isfile(filepath):
            current_modified = os.path.getmtime(filepath)
            previous_modified = file_monitors[folder_path][filename]['modified']
            if current_modified != previous_modified:
                print(f"\n  📁 MODIFIED: {filename}")
                log_message(f"Modified: {filepath}")
                send_email(f"File Modified: {filename}", 
                          f"File: {filename}\nFolder: {folder_path}\nTime: {datetime.datetime.now()}")
                file_monitors[folder_path][filename] = {
                    'size': os.path.getsize(filepath),
                    'modified': current_modified
                }
    
    # Removed files
    removed_files = previous_files - current_files
    for filename in removed_files:
        print(f"\n  📁 REMOVED: {filename}")
        log_message(f"Removed: {os.path.join(folder_path, filename)}")
        del file_monitors[folder_path][filename]

def execute_file_cleanup(task):
    folder = task.get("folder_path", "")
    if os.path.exists(folder):
        files = os.listdir(folder)
        print(f"     🗑️ CLEANUP: {folder} - {len(files)} files")
        log_message(f"Cleanup: {folder} - {len(files)} files")

def execute_file_monitor(task):
    folder = task.get("folder_path", "")
    if folder:
        monitor_folder(folder, task)

def get_file_monitors():
    return file_monitors
