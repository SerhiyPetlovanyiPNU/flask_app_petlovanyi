from flask_wtf import FlaskForm
from wtforms import (
    StringField, TextAreaField, PasswordField,
    BooleanField, SelectField
)
from wtforms.validators import DataRequired, Email, Length, Regexp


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



class PostForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(min=3, max=200)])
    content = TextAreaField("Content", validators=[DataRequired(), Length(min=5)])
