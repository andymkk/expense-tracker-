import random

from faker import Faker

from config import app, db
from models import Expense, User

fake = Faker()

CATEGORIES = ["Food", "Transport", "Rent", "Airtime", "Entertainment"]

with app.app_context():
    Expense.query.delete()
    User.query.delete()

    for username in ["alice", "brian", "carol"]:
        user = User(username=username)
        user.set_password("password123")

        for _ in range(15):
            user.expenses.append(
                Expense(
                    title=fake.sentence(nb_words=3).rstrip("."),
                    amount=round(random.uniform(50, 5000), 2),
                    category=random.choice(CATEGORIES),
                    spent_on=fake.date_between(start_date="-90d", end_date="today"),
                )
            )

        db.session.add(user)

    db.session.commit()
    print("Database seeded.")
