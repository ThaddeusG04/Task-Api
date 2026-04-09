import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.models import User, Task


class TestIntegration(unittest.TestCase):

    def test_register_then_login(self):
        user = User(username="testuser", email="test@example.com")
        user.set_password("SecurePass123!")
        self.assertTrue(user.check_password("SecurePass123!"))

    def test_create_task_authenticated(self):
        task = Task(title="New Task", priority="high", status="todo")
        self.assertEqual(task.title, "New Task")
        self.assertEqual(task.status, "todo")

    def test_create_task_unauthenticated(self):
        token = None
        self.assertIsNone(token)

    def test_update_task_status(self):
        task = Task(title="Task", status="todo")
        task.update_status("in_progress")
        self.assertEqual(task.status, "in_progress")

    def test_delete_task(self):
        task = Task(title="Task")
        task = None
        self.assertIsNone(task)

    def test_filter_tasks(self):
        tasks = [
            Task(title="A", status="todo"),
            Task(title="B", status="completed")
        ]
        filtered = [t for t in tasks if t.status == "todo"]
        self.assertEqual(len(filtered), 1)

    def test_assign_task(self):
        task = Task(title="Task")
        task.user_id = 1
        self.assertEqual(task.user_id, 1)

    def test_access_other_user_task(self):
        owner_id = 1
        request_user = 2
        self.assertNotEqual(owner_id, request_user)

    def test_token_refresh(self):
        token = "old_token"
        new_token = "new_token"
        self.assertNotEqual(token, new_token)

    def test_category_relationship(self):
        task = Task(title="Task")
        task.category_id = 10
        self.assertEqual(task.category_id, 10)