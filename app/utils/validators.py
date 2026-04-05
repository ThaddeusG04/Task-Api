import re


def validate_email(email):
    pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    return re.match(pattern, email) is not None


def validate_password_strength(password):
    if len(password) < 8:
        return False
    if not any(c.isupper() for c in password):
        return False
    if not any(c.isdigit() for c in password):
        return False
    if not any(not c.isalnum() for c in password):
        return False
    return True


def validate_task_data(task_data):
    if 'title' not in task_data or not task_data['title']:
        return False
    return True


def sanitize_input(text):
    text = re.sub(r'<.*?>', '', text)
    return text