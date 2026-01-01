from src.models import Task
from src.storage import InMemoryStorage
from typing import List, Optional

class TaskNotFound(Exception):
    """Exception raised when a task is not found."""
    pass

class InvalidTaskData(Exception):
    """Exception raised when task data is invalid."""
    pass

class TodoService:
    """Encapsulates the business logic for managing todo tasks."""
    def __init__(self, storage: InMemoryStorage):
        self._storage = storage

    def add_task(self, title: str) -> Task:
        """Adds a new task to the todo list."""
        if not title or not title.strip():
            raise InvalidTaskData("Task title cannot be empty.")
        new_task = Task(title=title)
        return self._storage.save_task(new_task)

    def get_all_tasks(self) -> List[Task]:
        """Retrieves all tasks."""
        return sorted(self._storage.get_all_tasks(), key=lambda task: task.id)

    def update_task(self, task_id: int, new_title: str) -> Task:
        """Updates a task's title."""
        if not new_title or not new_title.strip():
            raise InvalidTaskData("New title cannot be empty.")
        
        task = self._storage.get_task(task_id)
        if not task:
            raise TaskNotFound(f"Task with ID {task_id} not found.")
        
        task.title = new_title
        return self._storage.save_task(task)

    def toggle_task_completion(self, task_id: int) -> Task:
        """Toggles the completion status of a task."""
        task = self._storage.get_task(task_id)
        if not task:
            raise TaskNotFound(f"Task with ID {task_id} not found.")
        
        task.completed = not task.completed
        return self._storage.save_task(task)

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        if not self._storage.delete_task(task_id):
            raise TaskNotFound(f"Task with ID {task_id} not found.")
        return True



