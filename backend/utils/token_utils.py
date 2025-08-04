"""
Utility functions for token creation and verification.

For a real system you would implement JWT or another secure token
mechanism. This placeholder uses simple strings for demonstration
purposes only and should not be used in a production environment.
"""

import secrets
from typing import Optional


def create_token(user_id: str) -> str:
    """Return a pseudo-random token associated with a user.

    Args:
        user_id: Identifier of the authenticated user.

    Returns:
        A hex string token.
    """
    return secrets.token_hex(16)


def verify_token(token: str) -> Optional[str]:
    """Verify a token and return the associated user ID if valid.

    Args:
        token: The token to verify.

    Returns:
        The user ID if the token is valid, otherwise None.

    Note:
        This stub implementation always returns a static user ID.
    """
    # In a real implementation you would look up the token in a
    # datastore. Here we simply return a dummy user ID if the token
    # has the correct length.
    if token and len(token) == 32:
        return "demo-user"
    return None