# tasks/print_tasks.py
from utils.logger import log_message
from utils.email_sender import send_email
import datetime

def execute_print_task(task):
    task_name = task.get("name", "Task")
    message = task.get("message", "No message")
    
    print(f"     💬 MESSAGE: {message}")
    log_message(f"Printed message: {message}")
    
    # Send email notification
    send_email(f"Task Completed: {task_name}", 
               f"Task: {task_name}\nMessage: {message}\nTime: {datetime.datetime.now()}")
