from datetime import datetime


class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.password_hash = None

    def set_password(self, password):
        # simple "hash" for testing (not real security)
        self.password_hash = "hashed_" + password

    def check_password(self, password):
        return self.password_hash == "hashed_" + password

    def validate_email(self):
        if "@" not in self.email:
            raise ValueError("Invalid email format")

    def __str__(self):
        return self.username


class Task:
    VALID_STATUSES = ["todo", "in_progress", "completed"]

    def __init__(self, title, description=None, priority="low", status="todo", due_date=None):
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.due_date = due_date
        self.id = 1  # simple placeholder ID

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid status")

        # prevent going backward from completed → todo
        if self.status == "completed" and new_status == "todo":
            raise ValueError("Invalid status transition")

        self.status = new_status

    def validate_due_date(self):
        if self.due_date and self.due_date < datetime.now():
            raise ValueError("Due date cannot be in the past")