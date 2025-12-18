from flask_wtf import FlaskForm
from wtforms import (
    StringField, TextAreaField, PasswordField,
    BooleanField, SelectField
)
from wtforms.validators import DataRequired, Email, Length, Regexp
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

