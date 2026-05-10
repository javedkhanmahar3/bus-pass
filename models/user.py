# ============================================================
# models/user.py - User Model
# Handles user data structure and Flask-Login integration
# ============================================================

from flask_login import UserMixin
from bson import ObjectId


class User(UserMixin):
    """
    User model that wraps a MongoDB document.
    UserMixin provides default implementations for:
      - is_authenticated, is_active, is_anonymous, get_id()
    """

    def __init__(self, user_doc):
        self.id        = str(user_doc['_id'])   # Flask-Login needs string id
        self.username  = user_doc['username']
        self.email     = user_doc['email']
        self.password  = user_doc['password']   # stored as bcrypt hash
        self.is_admin  = user_doc.get('is_admin', False)

    def get_id(self):
        """Return the user id as a string (required by Flask-Login)."""
        return self.id


def load_user_by_id(user_id, db):
    """
    Called by Flask-Login's @login_manager.user_loader.
    Fetches the user document from MongoDB using the stored session id.
    Returns None if not found (session becomes invalid).
    """
    try:
        user_doc = db.users.find_one({'_id': ObjectId(user_id)})
        if user_doc:
            return User(user_doc)
    except Exception:
        pass
    return None
