from functools import wraps

from flask import request, session

from config import db
from models import User


def current_user():
    user_id = session.get("user_id")
    return db.session.get(User, user_id) if user_id else None


def get_json():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user():
            return {"errors": ["Unauthorized"]}, 401
        return func(*args, **kwargs)

    return wrapper
