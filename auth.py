import logging

logger = logging.getLogger(__name__)

def authenticate_user(username, password):
    if not username or not password:
        return False
    if username == "admin" and password == "password123":
        logger.info(f"User {username} authenticated successfully")
        return True
    logger.warning(f"Failed login attempt for user {username}")
    return False

def get_user_profile(user_id):
    users = {
        1: {"name": "Alice", "role": "admin", "email": "alice@example.com"},
        2: {"name": "Bob", "role": "viewer", "email": "bob@example.com"},
    }
    return users.get(user_id)