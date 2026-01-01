from typing import List
from src.domain import TodoService, InvalidTaskData, TaskNotFound

def parse_command(command_line: str) -> tuple[str, list[str]]:
    """Parses a command line string into a command and its arguments."""
    parts = command_line.strip().split(maxsplit=1)
    command = parts[0].lower() if parts else ""
    
    if len(parts) > 1:
        if command == 'add':
            # For 'add', the rest of the string is the title
            args = [parts[1]]
        else:
            # For other commands, split the rest of the string
            args = parts[1].split()
    else:
        args = []
        
    return command, args

def handle_add_task(service: TodoService, args: List[str]):
    """Handles the 'add' command."""
    if not args:
        print("\nError: Please provide a task title. Usage: add <title>\n")
        return

    title = args[0]
    try:
        task = service.add_task(title)
        print(f"\nTask '{task.title}' (ID: {task.id}) added.\n")
    except InvalidTaskData as e:
        print(f"\nError: {e}\n")

def handle_view_tasks(service: TodoService):
    """Handles the 'view' command."""
    tasks = service.get_all_tasks()
    if not tasks:
        print("\nNo tasks found.\n")
        return

    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{status} {task.id}: {task.title}")
    print("------------------\n")

def handle_update_task(service: TodoService, args: List[str]):
    """Handles the 'update' command."""
    if len(args) < 2:
        print("\nError: Please provide a task ID and a new title. Usage: update <id> <new_title>\n")
        return
    
    try:
        task_id = int(args[0])
        new_title = " ".join(args[1:])
        updated_task = service.update_task(task_id, new_title)
        print(f"\nTask {updated_task.id} updated to '{updated_task.title}'.\n")
    except ValueError:
        print(f"\nError: Invalid task ID '{args[0]}'. Please provide a number.\n")
    except (TaskNotFound, InvalidTaskData) as e:
        print(f"\nError: {e}\n")

def handle_toggle_task(service: TodoService, args: List[str]):
    """Handles the 'complete' command."""
    if not args:
        print("\nError: Please provide a task ID. Usage: complete <id>\n")
        return
    
    try:
        task_id = int(args[0])
        task = service.toggle_task_completion(task_id)
        status = "complete" if task.completed else "incomplete"
        print(f"\nTask {task.id} ('{task.title}') marked as {status}.\n")
    except ValueError:
        print(f"\nError: Invalid task ID '{args[0]}'. Please provide a number.\n")
    except TaskNotFound as e:
        print(f"\nError: {e}\n")

def handle_delete_task(service: TodoService, args: List[str]):
    """Handles the 'delete' command."""
    if not args:
        print("\nError: Please provide a task ID. Usage: delete <id>\n")
        return
    
    try:
        task_id = int(args[0])
        if service.delete_task(task_id):
            print(f"\nTask {task_id} deleted successfully.\n")
    except ValueError:
        print(f"\nError: Invalid task ID '{args[0]}'. Please provide a number.\n")
    except TaskNotFound as e:
        print(f"\nError: {e}\n")

def display_help():
    """Displays available commands."""
    print("\nAvailable commands:")
    print("  add <title>             - Adds a new task")
    print("  view                    - Shows all tasks")
    print("  update <id> <new_title> - Updates a task's title")
    print("  complete <id>           - Toggles a task's completion status")
    print("  delete <id>             - Deletes a task")
    print("  help                    - Shows this help message")
    print("  exit                    - Quits the application\n")
