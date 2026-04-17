# main.py - Entry Point for DevOps Automation Engine
import os
from utils.config_loader import load_config
from cli.commands import print_help, cmd_start, cmd_stop, cmd_status, cmd_tasks, cmd_reload

def main():
    # Ensure directories exist
    os.makedirs("config", exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    
    print("\n" + "="*50)
    print("   DEVOPS AUTOMATION ENGINE")
    print("   MODULAR ARCHITECTURE")
    print("="*50)
    
    # Load config at startup
    if load_config():
        config_data = load_config()
        print("✅ Config loaded successfully")
    
    print_help()
    
    while True:
        try:
            cmd = input("cli> ").strip().lower()
            
            if cmd == "start":
                cmd_start()
            elif cmd == "stop":
                cmd_stop()
            elif cmd == "status":
                cmd_status()
            elif cmd == "tasks":
                cmd_tasks()
            elif cmd == "reload":
                cmd_reload()
            elif cmd == "help":
                print_help()
            elif cmd in ["exit", "quit"]:
                if cmd_stop():
                    pass
                print("\n👋 Goodbye!\n")
                break
            elif cmd == "":
                continue
            else:
                print(f"\n❌ Unknown command: '{cmd}'\n")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!\n")
            break

if __name__ == "__main__":
    main()
