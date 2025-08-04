"""
Service functions for managing user accounts.

This stub implementation stores users in memory. It provides simple
helpers to authenticate and register users. Passwords are stored in
plain text which is insecure – do not use this in production.
"""

from typing import Optional, Dict
from ..models.user_model import User

_users: Dict[str, User] = {}


def create_user(username: str, password: str) -> Dict[str, str]:
    """Create a new user and return its representation."""
    user = User(username=username, password=password)
    _users[user.username] = user
    return user.model_dump()


def authenticate_user(username: str, password: str) -> Optional[Dict[str, str]]:
    """Authenticate a user by username and password."""
    user = _users.get(username)
    if user and user.password == password:
        return user.model_dump()
    return None