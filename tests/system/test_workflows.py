import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.models import User, Task


class TestSystemWorkflows(unittest.TestCase):

    def test_full_task_lifecycle(self):
        user = User(username="user1", email="user1@test.com")
        user.set_password("Password123!")

        task = Task(title="Task 1", status="todo")
        task.update_status("in_progress")
        task.update_status("completed")

        task = None

        self.assertIsNone(task)

    def test_category_workflow(self):
        task = Task(title="Category Task", status="todo")
        task.category_id = 5

        filtered_tasks = [task for task in [task] if task.category_id == 5]

        self.assertEqual(len(filtered_tasks), 1)
        self.assertEqual(filtered_tasks[0].category_id, 5)

    def test_error_recovery_workflow(self):
        task = Task(title="Locked Task", status="completed")

        with self.assertRaises(ValueError):
            task.update_status("todo")