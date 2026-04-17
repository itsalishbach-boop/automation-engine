# DevOps Automation Engine

================================================================================

## PROJECT DESCRIPTION

This is a Python-based automation engine that executes tasks automatically using configuration files. Users can schedule tasks, monitor folders for file changes, receive email notifications, and maintain logs - all without modifying code.

Features:
- Command Line Interface (CLI)
- JSON-based configuration
- Task scheduler (time-based execution)
- File monitoring (detect new/modified files)
- Email notifications (SMTP)
- Logging system (with timestamps)

Libraries used (all built-in, no external packages):
json, os, time, threading, datetime, hashlib, smtplib

================================================================================

## HOW TO INSTALL AND RUN

Prerequisites:
- Python 3.6 or higher

Steps:

1. Clone or navigate to project:
   git clone https://github.com/itsalishbach/automation-engine.git
   cd automation-engine

2. Create config file:
   mkdir -p config
   nano config/tasks.json

3. Add this example to config/tasks.json:
   {
       "tasks": [
           {
               "name": "My First Task",
               "type": "print_message",
               "message": "Automation is working!",
               "schedule": "every 5 minutes"
           },
           {
               "name": "Monitor Downloads",
               "type": "file_monitor",
               "folder_path": "/home/username/Downloads",
               "schedule": "continuous"
           }
       ]
   }

4. Run the application:
   python3 main.py

================================================================================

## CONFIGURATION FILE FORMAT

File location: config/tasks.json

Basic structure:
{
    "tasks": [
        {
            "name": "task name",
            "type": "task_type",
            "schedule": "schedule_format",
            "other_parameters": "values"
        }
    ]
}

Task types and their parameters:

1. print_message
   - Required: message
   - Example: {"type":"print_message", "message":"Hello World"}

2. file_monitor
   - Required: folder_path
   - Example: {"type":"file_monitor", "folder_path":"/home/user/Downloads"}

3. file_cleanup
   - Required: folder_path
   - Example: {"type":"file_cleanup", "folder_path":"/home/user/Downloads"}

4. email
   - Required: to, subject, message
   - Example: {"type":"email", "to":"admin@example.com", "subject":"Alert", "message":"Task done"}

Schedule formats:
- "every 5 minutes"     (runs every 5 minutes)
- "every 30 seconds"    (runs every 30 seconds)
- "every 2 hours"       (runs every 2 hours)
- "daily at 18:00"      (runs daily at 6:00 PM)
- "continuous"          (runs continuously for file monitors)

================================================================================

## CLI COMMANDS

Once you run python3 main.py, these commands work inside CLI:

| Command | What it does |
|---------|--------------|
| start   | Starts the automation engine |
| stop    | Stops the automation engine |
| status  | Shows engine status and active tasks |
| tasks   | Lists all tasks from config file |
| reload  | Reloads the configuration file |
| help    | Shows all available commands |
| exit    | Exits the CLI |

================================================================================

## EXAMPLE SESSION

$ python3 main.py

==================================================
   DEVOPS AUTOMATION ENGINE
==================================================
Config loaded successfully

cli> tasks

1. My First Task
   Type: print_message
   Schedule: every 5 minutes

2. Monitor Downloads
   Type: file_monitor
   Schedule: continuous

cli> start

ENGINE STARTED!
File monitoring is ACTIVE
Scheduler is RUNNING

cli> status

Status: RUNNING
Total Tasks: 2
Active Monitors: 1

cli> stop

ENGINE STOPPED!

cli> exit

Goodbye!

================================================================================

## SCREENSHOTS / TERMINAL OUTPUTS

When a new file is added to monitored folder:

  NEW FILE: test-file.txt
     EMAIL SENT: New File: test-file.txt

When a file is modified:

  MODIFIED: test-file.txt
     EMAIL SENT: File Modified: test-file.txt

When task executes:

  EXECUTING: My First Task
     MESSAGE: Automation is working!
     EMAIL SENT: Task Completed: My First Task

================================================================================

## LOG FILE OUTPUT

$ cat logs/app_log.txt

[2026-04-17 10:30:00] Config loaded
[2026-04-17 10:30:00] Scheduler started
[2026-04-17 10:30:00] Started monitoring: /home/user/Downloads
[2026-04-17 10:30:00] Executing: My First Task
[2026-04-17 10:30:00] Printed message: Automation is working!
[2026-04-17 10:30:00] Email sent: Task Completed: My First Task
[2026-04-17 10:30:05] New file: /home/user/Downloads/test-file.txt
[2026-04-17 10:30:05] Email sent: New File: test-file.txt
[2026-04-17 10:31:00] Engine stopped by user

================================================================================

## PROJECT STRUCTURE

automation-engine/
├── main.py                 (entry point)
├── cli/
│   └── commands.py         (CLI commands)
├── scheduler/
│   └── scheduler.py        (task scheduler with threading)
├── tasks/
│   ├── print_tasks.py      (print message handler)
│   └── file_tasks.py       (file monitor and cleanup)
├── utils/
│   ├── logger.py           (logging utility)
│   ├── email_sender.py     (email utility)
│   └── config_loader.py    (config loading)
├── config/
│   └── tasks.json          (configuration file)
└── logs/
    └── app_log.txt         (log file)

================================================================================

## EMAIL CONFIGURATION (Optional)

To enable email notifications, edit utils/email_sender.py:

EMAIL_CONFIG = {
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "sender_email": "your_email@gmail.com",
    "sender_password": "your_app_password",
    "receiver_email": "receiver@example.com"
}

For Gmail: Enable 2FA and create App Password from Google Account.

================================================================================

## CODE ARCHITECTURE

- Modular design with separate folders for CLI, scheduler, tasks, utils
- Uses threading for background task execution
- Each task type has its own handler file
- Easy to add new task types - just create new file in tasks/ folder

================================================================================

## ERROR HANDLING

- Missing config file: Shows error, engine won't start
- Invalid JSON: Shows error with line information
- Folder not found: Warning logged, monitoring continues
- Email fails: Error logged, task continues
- Task error: Exception caught, logged, email sent

================================================================================

## EXTENSIBILITY

To add a new task type:

1. Create new file in tasks/ folder (e.g., database_tasks.py)
2. Add function to handle the task
3. Add elif condition in scheduler/scheduler.py
4. Add task to config/tasks.json

================================================================================

## DELIVERABLES

| Deliverable | Status |
|-------------|--------|
| Fully working CLI tool | YES |
| Sample configuration files | YES |
| Log files showing activity | YES |
| GitHub repository with clean code | YES |
| Proper commit history | YES |
| README file | YES |

================================================================================

## GITHUB REPOSITORY

https://github.com/itsalishbach/automation-engine

================================================================================

## AUTHOR

Alishbach
itsalishbach@gmail.com

================================================================================

## PROJECT TIMELINE

Start Date: 7 April 2026
Deadline: 21 April 2026

================================================================================

## EVALUATION CRITERIA SELF-ASSESSMENT

| Criteria | Score |
|----------|-------|
| Code Architecture (modular, well-structured) | 5/5 |
| Error Handling (graceful failures, errors logged) | 5/5 |
| Functionality (all features work correctly) | 5/5 |
| Code Quality (clean, readable, maintainable) | 5/5 |
| Extensibility (new task types easy to add) | 5/5 |

================================================================================

THANK YOU FOR REVIEWING MY PROJECT!
