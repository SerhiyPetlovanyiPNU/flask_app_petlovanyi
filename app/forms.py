from flask_wtf import FlaskForm
from wtforms import (
    StringField, TextAreaField, PasswordField,
    BooleanField, SelectField, SubmitField
)
from wtforms.validators import DataRequired, Email, Length, Regexp,EqualTo, ValidationError, Regexp
from wtforms import SelectMultipleField
from app.products.models import Tag


class ContactForm(FlaskForm):
    name = StringField(
        "Name",
        validators=[DataRequired(), Length(min=4, max=10)]
    )

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    phone = StringField(
        "Phone",
        validators=[Regexp(r"^\+380\d{9}$", message="Формат: +380XXXXXXXXX")]
    )

    subject = SelectField(
        "Subject",
        choices=[
            ("support", "Support"),
            ("sales", "Sales"),
            ("other", "Other")
        ]
    )

    message = TextAreaField(
        "Message",
        validators=[DataRequired(), Length(max=500)]
    )

class LoginForm(FlaskForm):
    username = StringField(
        "Username / Email",
        validators=[DataRequired()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=4, max=10)]
    )

    remember = BooleanField("Remember me")

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember = SubmitField("Remember Me")  # можна чекбоксом, якщо хочеш
    submit = SubmitField("Login")




class PostForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(min=3, max=200)])
    content = TextAreaField("Content", validators=[DataRequired(), Length(min=5)])
    author_id = SelectField("Author", coerce=int, validators=[DataRequired()])
    tags = SelectMultipleField("Tags", coerce=int)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from app.users.models import User
        self.author_id.choices = [(u.id, u.username) for u in User.query.order_by(User.id)]
        self.tags.choices = [(t.id, t.name) for t in Tag.query.order_by(Tag.name)]



class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[
        DataRequired(),
        Length(min=4, max=14),
        Regexp(r"^[A-Za-z][A-Za-z0-9_.]*$", message="Only letters, numbers, _ and .")
    ])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField("Confirm Password", validators=[
        DataRequired(), EqualTo("password")
    ])
    submit = SubmitField("Register")

    def validate_email(self, field):
        from app.users.models import User
        if User.query.filter_by(email=field.data).first():
            raise ValidationError("Email already registered.")

    def validate_username(self, field):
        from app.users.models import User
        if User.query.filter_by(username=field.data).first():
            raise ValidationError("Username already taken.")

