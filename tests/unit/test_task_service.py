import os
import sys
import unittest
from unittest.mock import patch

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.services.task_service import TaskService
from app.models import Task


class TestTaskService(unittest.TestCase):
    def setUp(self):
        self.task_service = TaskService()

    @patch('app.services.task_service.db.session')
    def test_create_task_success(self, mock_session):
        task_data = {
            'title': 'New Task',
            'description': 'Task description',
            'priority': 'high',
            'status': 'todo'
        }

        result = self.task_service.create_task(1, task_data)

        self.assertIsNotNone(result)
        self.assertEqual(result.title, 'New Task')
        self.assertEqual(result.priority, 'high')
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()

    @patch('app.services.task_service.NotificationService')
    def test_complete_task_sends_notification(self, mock_notification_class):
        task = Task(title='Test Task', status='in_progress')

        result = self.task_service.complete_task(task)

        self.assertEqual(result.status, 'completed')
        mock_notification_class.return_value.send_completion_email.assert_called_once_with(task)

    def test_get_user_tasks_filters_correctly(self):
        filters = {'status': 'todo', 'priority': 'high'}

        tasks = self.task_service.get_user_tasks(1, filters)

        self.assertEqual(len(tasks), 2)
        for task in tasks:
            self.assertEqual(task.status, 'todo')
            self.assertEqual(task.priority, 'high')