import unittest
from src.storage import InMemoryStorage
from src.models import Task

class TestInMemoryStorage(unittest.TestCase):
    def setUp(self):
        self.storage = InMemoryStorage()

    def test_save_new_task(self):
        task = Task(title="New Task")
        saved_task = self.storage.save_task(task)
        self.assertIsNotNone(saved_task.id)
        self.assertEqual(saved_task.title, "New Task")
        retrieved_task = self.storage.get_task(saved_task.id)
        self.assertEqual(saved_task, retrieved_task)

    def test_save_existing_task(self):
        task = Task(title="Original Title")
        saved_task = self.storage.save_task(task)
        
        saved_task.title = "Updated Title"
        updated_task = self.storage.save_task(saved_task)
        
        self.assertEqual(updated_task.id, saved_task.id)
        retrieved_task = self.storage.get_task(saved_task.id)
        self.assertEqual(retrieved_task.title, "Updated Title")

    def test_get_task(self):
        task = self.storage.save_task(Task(title="Test Task"))
        retrieved_task = self.storage.get_task(task.id)
        self.assertEqual(task, retrieved_task)

    def test_get_task_not_found(self):
        self.assertIsNone(self.storage.get_task(999))

    def test_get_all_tasks(self):
        self.storage.save_task(Task(title="Task 1"))
        self.storage.save_task(Task(title="Task 2"))
        tasks = self.storage.get_all_tasks()
        self.assertEqual(len(tasks), 2)

    def test_delete_task(self):
        task = self.storage.save_task(Task(title="Test Task"))
        self.assertTrue(self.storage.delete_task(task.id))
        self.assertIsNone(self.storage.get_task(task.id))

    def test_delete_task_not_found(self):
        self.assertFalse(self.storage.delete_task(999))

if __name__ == '__main__':
    unittest.main()
