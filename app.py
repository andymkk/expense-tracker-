from config import api, app
from resources.auth import CheckSession, Login, Logout, Signup
from resources.expenses import ExpenseById, Expenses

api.add_resource(Signup, "/signup")
api.add_resource(Login, "/login")
api.add_resource(Logout, "/logout")
api.add_resource(CheckSession, "/check_session")
api.add_resource(Expenses, "/expenses")
api.add_resource(ExpenseById, "/expenses/<int:expense_id>")

if __name__ == "__main__":
    app.run(port=5555, debug=True)
