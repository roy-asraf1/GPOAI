"""
Model definitions for user accounts.

This simple user model stores usernames and unhashed passwords. Do
not use this approach in production; always store salted hashes of
passwords and enforce strong password policies.
"""

from pydantic import BaseModel, Field
from uuid import uuid4


class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    username: str
    password: str  # DO NOT store plain text passwords in production