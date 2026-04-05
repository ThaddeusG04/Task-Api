import os
import sys
import unittest
from datetime import datetime, timedelta

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.models import User, Task


class TestUserModel(unittest.TestCase):
    def test_password_hashing(self):
        user = User(username='testuser', email='test@example.com')
        user.set_password('SecurePass123!')

        assert user.password_hash != 'SecurePass123!'
        assert user.check_password('SecurePass123!')
        assert not user.check_password('WrongPassword123!')

    def test_email_validation(self):
        user = User(username='testuser', email='invalid-email')

        with self.assertRaises(ValueError):
            user.validate_email()

    def test_user_repr(self):
        user = User(username='testuser', email='test@example.com')
        assert str(user) == 'testuser'


class TestTaskModel(unittest.TestCase):
    def test_task_creation(self):
        task = Task(
            title='Test Task',
            description='Test Description',
            priority='high',
            status='todo'
        )

        assert task.title == 'Test Task'
        assert task.priority == 'high'
        assert task.status == 'todo'

    def test_task_status_transitions(self):
        task = Task(title='Test Task', status='todo')

        task.update_status('in_progress')
        assert task.status == 'in_progress'

        task.update_status('completed')
        assert task.status == 'completed'

    def test_invalid_status_transition(self):
        task = Task(title='Test Task', status='completed')

        with self.assertRaises(ValueError):
            task.update_status('todo')

    def test_task_due_date_validation(self):
        past_date = datetime.now() - timedelta(days=1)
        task = Task(title='Late Task', due_date=past_date)

        with self.assertRaises(ValueError):
            task.validate_due_date()