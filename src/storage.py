from typing import Dict, List, Optional
from src.models import Task

class InMemoryStorage:
    """Manages in-memory storage for tasks."""
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._last_id = 0

    def _generate_id(self) -> int:
        """Generates a unique ID for a new task."""
        self._last_id += 1
        return self._last_id
    def save_task(self, task: Task) -> Task:
        """Saves a task to storage, assigning an ID if new."""
        if task.id is None:
            # Create a new Task object with the generated ID, copying other attributes
            new_id = self._generate_id()
            task_with_id = Task(id=new_id, title=task.title, completed=task.completed)
            self._tasks[new_id] = task_with_id
            return task_with_id
        else:
            # Existing task, just update it
            self._tasks[task.id] = task
            return task


    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieves a task by its ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Retrieves all tasks."""
        return list(self._tasks.values())

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False





