import os
import sys

import pytest

# Must be set before the app is imported so tests never touch app.db
os.environ["DATABASE_URI"] = "sqlite:///:memory:"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: E402
from config import db  # noqa: E402


@pytest.fixture
def make_client():
    with app.app_context():
        db.create_all()

    yield app.test_client

    with app.app_context():
        db.drop_all()
