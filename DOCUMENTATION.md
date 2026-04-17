# DevOps Automation Engine - Inline Documentation

## File: main.py

```python
"""
DevOps Automation Engine - Main Entry Point
This file starts the CLI interface and manages the main loop.
"""

def main():
    """Main function - entry point of the application"""
    # Create necessary directories if they don't exist
    os.makedirs("config", exist_ok=True)  # For JSON config files
    os.makedirs("logs", exist_ok=True)     # For log files
    
    # Load configuration file at startup
    if load_config():
        print("Config loaded successfully")
    
    # Main CLI loop - runs until user types 'exit'
    while True:
        cmd = input("cli> ").strip().lower()
        
        if cmd == "start":
            cmd_start()      # Start the engine
        elif cmd == "stop":
            cmd_stop()       # Stop the engine
        elif cmd == "status":
            cmd_status()     # Show engine status
        elif cmd == "tasks":
            cmd_tasks()      # List all tasks
        elif cmd == "reload":
            cmd_reload()     # Reload config file
        elif cmd == "exit":
            break            # Exit the program
"""
Config Loader - Reads and parses JSON configuration files
"""

config_data = None  # Global variable to store configuration

def load_config():
    """Load tasks from config/tasks.json file"""
    global config_data
    
    try:
        with open("config/tasks.json", "r") as file:
            config_data = json.load(file)
            return True
    except FileNotFoundError:
        print("config/tasks.json not found!")
        return False
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}")
        return False

def get_config():
    """Return the current configuration data"""
    global config_data
    return config_data
"""
Logger - Handles all logging operations with timestamps
"""

def log_message(msg):
    """Write log message with timestamp to both console and file"""
    # Get current timestamp
    current_time = datetime.datetime.now()
    time_string = current_time.strftime("%Y-%m-%d %H:%M:%S")
    
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    
    # Print to console
    print(f"[{time_string}] {msg}")
    
    # Append to log file
    with open("logs/app_log.txt", "a") as log_file:
        log_file.write(f"[{time_string}] {msg}\n")
"""
Email Sender - Handles SMTP email notifications
"""

# Email configuration
EMAIL_CONFIG = {
    "smtp_server": "smtp.gmail.com",      # Gmail SMTP server
    "smtp_port": 587,                      # Port for TLS
    "sender_email": "your_email@gmail.com",   # Your email
    "sender_password": "your_app_password",   # App password
    "receiver_email": "receiver@example.com"  # Where to send
}

def send_email(subject, body):
    """Send email notification using SMTP"""
    try:
        # Create email message
        msg = MIMEMultipart()
        msg["From"] = EMAIL_CONFIG["sender_email"]
        msg["To"] = EMAIL_CONFIG["receiver_email"]
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))
        
        # Connect to SMTP server and send
        server = smtplib.SMTP(EMAIL_CONFIG["smtp_server"], EMAIL_CONFIG["smtp_port"])
        server.starttls()  # Enable encryption
        server.login(EMAIL_CONFIG["sender_email"], EMAIL_CONFIG["sender_password"])
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        return False
"""
Print Task - Handles print_message type tasks
"""

def execute_print_task(task):
    """Execute a print_message task"""
    # Extract task details
    task_name = task.get("name", "Task")
    message = task.get("message", "No message")
    
    # Print to console
    print(f"     MESSAGE: {message}")
    log_message(f"Printed message: {message}")
    
    # Send email notification
    send_email(
        f"Task Completed: {task_name}",
        f"Task: {task_name}\nMessage: {message}\nTime: {datetime.datetime.now()}"
    )
"""
File Tasks - Handles file monitoring and cleanup operations
"""

file_monitors = {}  # Dictionary to store state of monitored folders

def monitor_folder(folder_path, task):
    """Monitor a folder for file changes - NEW, MODIFIED, REMOVED"""
    global file_monitors
    
    # First time monitoring - initialize state
    if folder_path not in file_monitors:
        file_monitors[folder_path] = {}
        for filename in os.listdir(folder_path):
            filepath = os.path.join(folder_path, filename)
            if os.path.isfile(filepath):
                file_monitors[folder_path][filename] = {
                    'size': os.path.getsize(filepath),
                    'modified': os.path.getmtime(filepath)
                }
        return
    
    # Get current and previous file lists
    current_files = set(os.listdir(folder_path))
    previous_files = set(file_monitors[folder_path].keys())
    
    # Check for NEW files
    new_files = current_files - previous_files
    for filename in new_files:
        print(f"NEW FILE: {filename}")
        send_email(f"New File: {filename}", f"File: {filename}")
    
    # Check for MODIFIED files (compare modified time)
    for filename in current_files.intersection(previous_files):
        filepath = os.path.join(folder_path, filename)
        current_modified = os.path.getmtime(filepath)
        previous_modified = file_monitors[folder_path][filename]['modified']
        if current_modified != previous_modified:
            print(f"MODIFIED: {filename}")
            send_email(f"File Modified: {filename}", f"File: {filename}")

def execute_file_cleanup(task):
    """Execute file_cleanup task - reports files in folder"""
    folder = task.get("folder_path", "")
    if os.path.exists(folder):
        files = os.listdir(folder)
        print(f"CLEANUP: {folder} - {len(files)} files")

def execute_file_monitor(task):
    """Execute file_monitor task - starts monitoring a folder"""
    folder = task.get("folder_path", "")
    if folder:
        monitor_folder(folder, task)
"""
Scheduler - Manages time-based task execution using threading
"""

engine_running = False  # Global engine state
scheduler_thread = None  # Background thread reference

def parse_schedule(schedule_string):
    """Convert schedule string to execution timing"""
    # Handle daily schedule: "daily at 18:00"
    if "daily at" in schedule_string:
        for part in schedule_string.split():
            if ":" in part:
                return ("daily", part)
    
    # Handle interval schedule: "every 5 minutes"
    if "every" in schedule_string:
        parts = schedule_string.split()
        for i, part in enumerate(parts):
            if part.isdigit():
                value = int(part)
                if i + 1 < len(parts):
                    unit = parts[i + 1]
                    if unit in ["minute", "minutes"]:
                        return ("interval", value * 60)  # to seconds
                    elif unit in ["second", "seconds"]:
                        return ("interval", value)
                    elif unit in ["hour", "hours"]:
                        return ("interval", value * 3600)  # to seconds
    
    return ("interval", 300)  # Default: 5 minutes

def run_scheduler():
    """Main scheduler loop - runs continuously in background thread"""
    global engine_running
    last_run = {}  # Track last execution time
    
    while engine_running:
        tasks = get_config().get("tasks", [])
        current_time = time.time()
        
        for task in tasks:
            schedule_type, value = parse_schedule(task.get("schedule", "every 5 minutes"))
            
            if schedule_type == "interval":
                last = last_run.get(task.get("name"), 0)
                if current_time - last >= value:
                    execute_task(task)
                    last_run[task.get("name")] = current_time
        
        time.sleep(2)  # Check every 2 seconds

def start_scheduler():
    """Start the scheduler in a background thread"""
    global engine_running, scheduler_thread
    engine_running = True
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
"""
CLI Commands - Handles all user commands from the command line
"""

def cmd_start():
    """Handle 'start' command - Start the automation engine"""
    if is_running():
        print("Engine already running!")
        return
    
    if start_scheduler():
        print("ENGINE STARTED!")
        send_email("Engine Started", f"Started at {datetime.datetime.now()}")

def cmd_stop():
    """Handle 'stop' command - Stop the automation engine"""
    if not is_running():
        print("Engine not running!")
        return
    
    stop_scheduler()
    send_email("Engine Stopped", f"Stopped at {datetime.datetime.now()}")
    print("ENGINE STOPPED!")

def cmd_status():
    """Handle 'status' command - Show engine status"""
    print(f"Status: {'RUNNING' if is_running() else 'STOPPED'}")
    print(f"Time: {datetime.datetime.now()}")
    
    tasks = get_config().get("tasks", [])
    print(f"Total Tasks: {len(tasks)}")
    
    monitors = get_file_monitors()
    if monitors:
        print(f"Active Monitors: {len(monitors)}")

def cmd_tasks():
    """Handle 'tasks' command - List all configured tasks"""
    tasks = get_config().get("tasks", [])
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t.get('name')}")
        print(f"   Type: {t.get('type')}")
        print(f"   Schedule: {t.get('schedule')}")

def print_help():
    """Display help information"""
    print("COMMANDS:")
    print("  start   - Start the automation engine")
    print("  stop    - Stop the automation engine")
    print("  status  - Show engine status")
    print("  tasks   - List all tasks")
    print("  reload  - Reload config file")
    print("  exit    - Exit CLI")

