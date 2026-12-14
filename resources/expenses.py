from flask import request
from flask_restful import Resource
from marshmallow import ValidationError

from config import db
from models import Expense
from resources.helpers import current_user, get_json, login_required
from schemas import ExpenseSchema, error_list


def find_expense(expense_id):
    # Filtering by owner means other users' records look like they don't exist
    return Expense.query.filter_by(id=expense_id, user_id=current_user().id).first()


NOT_FOUND = {"errors": ["Expense not found."]}, 404


class Expenses(Resource):
    method_decorators = [login_required]

    def get(self):
        page = max(request.args.get("page", 1, type=int), 1)
        per_page = min(max(request.args.get("per_page", 10, type=int), 1), 50)

        result = (
            Expense.query.filter_by(user_id=current_user().id)
            .order_by(Expense.spent_on.desc(), Expense.id.desc())
            .paginate(page=page, per_page=per_page, error_out=False)
        )

        return {
            "expenses": ExpenseSchema(many=True).dump(result.items),
            "page": result.page,
            "per_page": result.per_page,
            "total": result.total,
            "total_pages": result.pages,
        }, 200

    def post(self):
        try:
            data = ExpenseSchema().load(get_json())
        except ValidationError as err:
            return {"errors": error_list(err)}, 422

        expense = Expense(**data, user_id=current_user().id)
        db.session.add(expense)
        db.session.commit()
        return ExpenseSchema().dump(expense), 201


class ExpenseById(Resource):
    method_decorators = [login_required]

    def get(self, expense_id):
        expense = find_expense(expense_id)
        if not expense:
            return NOT_FOUND
        return ExpenseSchema().dump(expense), 200

    def patch(self, expense_id):
        expense = find_expense(expense_id)
        if not expense:
            return NOT_FOUND

        try:
            data = ExpenseSchema().load(get_json(), partial=True)
        except ValidationError as err:
            return {"errors": error_list(err)}, 422

        for key, value in data.items():
            setattr(expense, key, value)
        db.session.commit()
        return ExpenseSchema().dump(expense), 200

    def delete(self, expense_id):
        expense = find_expense(expense_id)
        if not expense:
            return NOT_FOUND

        db.session.delete(expense)
        db.session.commit()
        return "", 204
