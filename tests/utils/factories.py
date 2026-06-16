# Test payload factories.
from typing import Dict


def user_create_payload(email: str = "user@example.com") -> Dict[str, str]:
    return {"email": email, "password": "password123", "full_name": "Test User"}


def user_login_payload(email: str = "user@example.com") -> Dict[str, str]:
    return {"email": email, "password": "password123"}
