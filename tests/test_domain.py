import unittest
from src.domain import TodoService, TaskNotFound, InvalidTaskData
from src.storage import InMemoryStorage
from src.models import Task

class TestTodoService(unittest.TestCase):
    def setUp(self):
        self.storage = InMemoryStorage()
        self.service = TodoService(self.storage)

    def test_add_task(self):
        task = self.service.add_task("Test Task")
        self.assertEqual(task.title, "Test Task")
        self.assertIsNotNone(task.id)
        retrieved_task = self.storage.get_task(task.id)
        self.assertEqual(task, retrieved_task)

    def test_add_task_empty_title(self):
        with self.assertRaises(InvalidTaskData):
            self.service.add_task("")

    def test_get_all_tasks(self):
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

    def test_update_task(self):
        task = self.service.add_task("Original Title")
        updated_task = self.service.update_task(task.id, "New Title")
        self.assertEqual(updated_task.title, "New Title")
        retrieved_task = self.storage.get_task(task.id)
        self.assertEqual(retrieved_task.title, "New Title")

    def test_update_task_not_found(self):
        with self.assertRaises(TaskNotFound):
            self.service.update_task(999, "New Title")

    def test_toggle_task_completion(self):
        task = self.service.add_task("Test Task")
        self.assertFalse(task.completed)
        
        updated_task = self.service.toggle_task_completion(task.id)
        self.assertTrue(updated_task.completed)
        
        updated_task = self.service.toggle_task_completion(task.id)
        self.assertFalse(updated_task.completed)

    def test_delete_task(self):
        task = self.service.add_task("Test Task")
        self.assertTrue(self.service.delete_task(task.id))
        with self.assertRaises(TaskNotFound):
            self.service.delete_task(task.id)

if __name__ == '__main__':
    unittest.main()
