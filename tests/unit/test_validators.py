import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.utils.validators import (
    validate_email,
    validate_password_strength,
    validate_task_data,
    sanitize_input
)


class TestValidators(unittest.TestCase):
    def test_valid_email_formats(self):
        valid_emails = [
            'user@example.com',
            'test.user@domain.co.uk',
            'user+tag@example.com'
        ]

        for email in valid_emails:
            self.assertTrue(validate_email(email))

    def test_invalid_email_formats(self):
        invalid_emails = [
            'invalid',
            '@example.com',
            'user@',
            'user name@example.com'
        ]

        for email in invalid_emails:
            self.assertFalse(validate_email(email))

    def test_password_strength_requirements(self):
        self.assertFalse(validate_password_strength('short'))
        self.assertFalse(validate_password_strength('nouppercase123!'))
        self.assertFalse(validate_password_strength('NoNumbers!'))
        self.assertFalse(validate_password_strength('NoSpecial123'))
        self.assertTrue(validate_password_strength('SecurePass123!'))

    def test_validate_task_data(self):
        self.assertTrue(validate_task_data({'title': 'Test Task'}))
        self.assertFalse(validate_task_data({'title': ''}))
        self.assertFalse(validate_task_data({}))

    def test_sanitize_input_removes_html(self):
        dirty_input = '<script>alert("hack")</script>Hello'
        clean = sanitize_input(dirty_input)

        self.assertNotIn('<script>', clean)
        self.assertNotIn('</script>', clean)
        self.assertIn('Hello', clean)