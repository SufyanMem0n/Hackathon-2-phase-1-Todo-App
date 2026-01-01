from src.storage import InMemoryStorage
from src.domain import TodoService
from src.cli import (
    parse_command, 
    handle_add_task, 
    handle_view_tasks, 
    handle_update_task,
    handle_toggle_task,
    handle_delete_task,
    display_help
)

def main():
    storage = InMemoryStorage()
    service = TodoService(storage)
    
    print("Welcome to the Todo App!")
    display_help()

    while True:
        try:
            command_line = input("> ").strip()
            if not command_line:
                continue
            if command_line.lower() == 'exit':
                break
            
            command, args = parse_command(command_line)

            if command == "add":
                handle_add_task(service, args)
            elif command == "view":
                handle_view_tasks(service)
            elif command == "update":
                handle_update_task(service, args)
            elif command == "complete":
                handle_toggle_task(service, args)
            elif command == "delete":
                handle_delete_task(service, args)
            elif command == "help":
                display_help()
            else:
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")
            
        except EOFError: # Handle Ctrl+D or Ctrl+Z
            print("\nExiting Todo App.")
            break
        except KeyboardInterrupt: # Handle Ctrl+C
            print("\nExiting Todo App.")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()

