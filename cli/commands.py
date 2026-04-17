# cli/commands.py
import datetime
from utils.config_loader import load_config, get_config
from utils.logger import log_message
from utils.email_sender import send_email
from scheduler.scheduler import start_scheduler, stop_scheduler, is_running
from tasks.file_tasks import get_file_monitors

def cmd_start():
    if is_running():
        print("\n⚠️ Engine already running!\n")
        return
    
    if start_scheduler():
        print("\n" + "="*50)
        print("🚀 ENGINE STARTED!")
        print("="*50)
        print("✅ File monitoring is ACTIVE")
        print("✅ Scheduler is RUNNING")
        print("✅ Email notifications are ENABLED\n")
        send_email("Engine Started", f"Automation engine started at {datetime.datetime.now()}")

def cmd_stop():
    if not is_running():
        print("\n⚠️ Engine not running!\n")
        return
    
    stop_scheduler()
    send_email("Engine Stopped", f"Automation engine stopped at {datetime.datetime.now()}")
    print("\n🛑 ENGINE STOPPED!\n")

def cmd_status():
    print("\n" + "-"*50)
    print("ENGINE STATUS")
    print("-"*50)
    print(f"Status: {'🟢 RUNNING' if is_running() else '🔴 STOPPED'}")
    print(f"Email: ✅ ENABLED")
    print(f"Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    config_data = get_config()
    if config_data:
        tasks = config_data.get("tasks", [])
        print(f"\n📋 Total Tasks: {len(tasks)}")
        for t in tasks:
            print(f"   • {t.get('name')} [{t.get('type')}]")
    
    file_monitors = get_file_monitors()
    if file_monitors:
        print(f"\n📁 Active Monitors: {len(file_monitors)}")
        for folder in file_monitors:
            print(f"   • {folder}")
    
    print("-"*50 + "\n")

def cmd_tasks():
    config_data = get_config()
    if not config_data:
        print("\n❌ No config loaded. Type 'reload'\n")
        return
    
    tasks = config_data.get("tasks", [])
    print("\n" + "-"*50)
    print("CONFIGURED TASKS")
    print("-"*50)
    
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t.get('name')}")
        print(f"   Type: {t.get('type')}")
        print(f"   Schedule: {t.get('schedule', 'every 5 minutes')}")
        if t.get('type') == 'file_monitor':
            print(f"   📁 Monitoring: {t.get('folder_path')}")
        if t.get('type') == 'print_message':
            print(f"   💬 Message: {t.get('message')}")
        print()
    
    print("-"*50 + "\n")

def cmd_reload():
    if is_running():
        print("\n⚠️ Stop engine first! Type 'stop'\n")
        return
    
    if load_config():
        print("\n✅ Config reloaded!\n")
    else:
        print("\n❌ Reload failed!\n")

def print_help():
    print("\nCOMMANDS:")
    print("  start   - Start engine + file monitoring")
    print("  stop    - Stop engine")
    print("  status  - Show engine status")
    print("  tasks   - List all tasks")
    print("  reload  - Reload config file")
    print("  help    - Show this help")
    print("  exit    - Exit CLI\n")
