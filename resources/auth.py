from flask import session
from flask_restful import Resource
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from config import db
from models import User
from resources.helpers import current_user, get_json, login_required
from schemas import SignupSchema, UserSchema, error_list


class Signup(Resource):
    def post(self):
        try:
            data = SignupSchema().load(get_json())
        except ValidationError as err:
            return {"errors": error_list(err)}, 422

        user = User(username=data["username"].strip())
        user.set_password(data["password"])

        try:
            db.session.add(user)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"errors": ["Username is already taken."]}, 422

        session["user_id"] = user.id
        return UserSchema().dump(user), 201


class Login(Resource):
    def post(self):
        data = get_json()
        username = str(data.get("username", "")).strip()
        password = str(data.get("password", ""))

        user = User.query.filter_by(username=username).first()
        if not user or not user.check_password(password):
            return {"errors": ["Invalid username or password."]}, 401

        session["user_id"] = user.id
        return UserSchema().dump(user), 200


class Logout(Resource):
    @login_required
    def delete(self):
        session.pop("user_id", None)
        return "", 204


class CheckSession(Resource):
    @login_required
    def get(self):
        return UserSchema().dump(current_user()), 200
