from marshmallow import Schema, ValidationError, fields, validate, validates_schema


def not_blank(value):
    if not value.strip():
        raise ValidationError("Cannot be blank.")


class SignupSchema(Schema):
    username = fields.String(required=True, validate=[not_blank, validate.Length(max=80)])
    # bcrypt only reads the first 72 bytes of a password
    password = fields.String(required=True, load_only=True, validate=validate.Length(min=6, max=72))
    password_confirmation = fields.String(required=True, load_only=True)

    @validates_schema
    def passwords_match(self, data, **kwargs):
        if data.get("password") != data.get("password_confirmation"):
            raise ValidationError("Passwords do not match.", "password_confirmation")


class UserSchema(Schema):
    id = fields.Integer()
    username = fields.String()


class ExpenseSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=[not_blank, validate.Length(max=100)])
    amount = fields.Float(required=True, validate=validate.Range(min=0, min_inclusive=False))
    category = fields.String(required=True, validate=[not_blank, validate.Length(max=50)])
    spent_on = fields.Date()


def error_list(err):
    """Flatten marshmallow errors into the list of strings the client expects."""
    return [
        f"{field}: {message}"
        for field, messages in err.messages.items()
        for message in messages
    ]
