# scheduler/scheduler.py
import time
import threading
import datetime
from utils.logger import log_message
from utils.config_loader import get_config
from tasks.print_tasks import execute_print_task
from tasks.file_tasks import execute_file_cleanup, execute_file_monitor

engine_running = False
scheduler_thread = None

def parse_schedule(schedule_string):
    schedule_string = schedule_string.lower()
    
    if "daily at" in schedule_string:
        for part in schedule_string.split():
            if ":" in part:
                return ("daily", part)
        return ("daily", "09:00")
    
    if "every" in schedule_string:
        parts = schedule_string.split()
        for i, part in enumerate(parts):
            if part.isdigit():
                value = int(part)
                if i + 1 < len(parts):
                    unit = parts[i + 1]
                    if unit in ["minute", "minutes"]:
                        return ("interval", value * 60)
                    elif unit in ["second", "seconds"]:
                        return ("interval", value)
                    elif unit in ["hour", "hours"]:
                        return ("interval", value * 3600)
    
    return ("interval", 300)

def execute_task(task):
    task_name = task.get("name", "Task")
    task_type = task.get("type", "")
    
    print(f"\n  🔧 EXECUTING: {task_name}")
    log_message(f"Executing: {task_name}")
    
    try:
        if task_type == "print_message":
            execute_print_task(task)
        elif task_type == "file_cleanup":
            execute_file_cleanup(task)
        elif task_type == "file_monitor":
            execute_file_monitor(task)
        
        log_message(f"Completed: {task_name}")
        
    except Exception as e:
        error_msg = str(e)
        print(f"     ❌ ERROR: {error_msg}")
        log_message(f"ERROR in {task_name}: {error_msg}")

def run_scheduler():
    global engine_running
    log_message("Scheduler started")
    last_run = {}
    
    while engine_running:
        try:
            config_data = get_config()
            if not config_data:
                time.sleep(1)
                continue
            
            tasks = config_data.get("tasks", [])
            current_time = time.time()
            
            for task in tasks:
                task_name = task.get("name", "Task")
                task_type = task.get("type", "")
                
                # File monitor tasks run continuously
                if task_type == "file_monitor":
                    execute_file_monitor(task)
                    continue
                
                # Scheduled tasks
                schedule = task.get("schedule", "every 5 minutes")
                schedule_type, value = parse_schedule(schedule)
                
                if schedule_type == "interval":
                    last = last_run.get(task_name, 0)
                    if current_time - last >= value:
                        execute_task(task)
                        last_run[task_name] = current_time
                elif schedule_type == "daily":
                    last = last_run.get(task_name)
                    now = datetime.datetime.now()
                    try:
                        t = datetime.datetime.strptime(value, "%H:%M").time()
                        today = datetime.datetime(now.year, now.month, now.day, t.hour, t.minute)
                        if (last is None or last.date() < today.date()) and now >= today:
                            execute_task(task)
                            last_run[task_name] = now
                    except:
                        pass
            
            time.sleep(2)
        except Exception as e:
            log_message(f"Scheduler error: {e}")
            time.sleep(5)

def start_scheduler():
    global engine_running, scheduler_thread
    if engine_running:
        return False
    engine_running = True
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    return True

def stop_scheduler():
    global engine_running
    engine_running = False
    time.sleep(1)
    return True

def is_running():
    return engine_running
