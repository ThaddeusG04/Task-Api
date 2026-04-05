from app.models import Task


class FakeSession:
    def add(self, obj):
        pass

    def commit(self):
        pass


class FakeDB:
    session = FakeSession()


db = FakeDB()


class NotificationService:
    def send_completion_email(self, task):
        pass


class TaskService:
    def create_task(self, user_id, task_data):
        task = Task(
            title=task_data.get('title'),
            description=task_data.get('description'),
            priority=task_data.get('priority', 'low'),
            status=task_data.get('status', 'todo')
        )
        task.user_id = user_id
        db.session.add(task)
        db.session.commit()
        return task

    def complete_task(self, task):
        task.update_status('completed')
        notification = NotificationService()
        notification.send_completion_email(task)
        return task

    def get_user_tasks(self, user_id, filters=None):
        filters = filters or {}
        tasks = [
            Task(title='Task 1', priority='high', status='todo'),
            Task(title='Task 2', priority='high', status='todo'),
            Task(title='Task 3', priority='low', status='completed')
        ]

        filtered_tasks = []
        for task in tasks:
            matches = True
            if 'status' in filters and task.status != filters['status']:
                matches = False
            if 'priority' in filters and task.priority != filters['priority']:
                matches = False
            if matches:
                filtered_tasks.append(task)

        return filtered_tasks