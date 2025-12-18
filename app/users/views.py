from flask import render_template, request, redirect, url_for, flash, session, make_response
from app.users import users_bp
from app.extensions import db, bcrypt
from app.users.models import User
from app.forms import RegistrationForm
from flask_login import login_required, current_user

@users_bp.route("/hi/<name>")
def greetings(name):
    age = request.args.get("age")  # може бути None
    return render_template("users/hi.html", title="Greeting Page", name=name, age=age)

@users_bp.route("/admin")
def admin():
    # редірект на greetings з фіксованими параметрами
    return redirect(url_for("users.greetings", name="Administrator", age=45))

# @users_bp.route("/account")
# def account():
#     username = session.get("username")
#     return render_template("users/account.html", username=username)



@users_bp.route("/account")
@login_required
def account():
    return render_template("users/account.html", user=current_user)


# @users_bp.route("/users")
# def users_list():
#     users = User.query.all()
#     return render_template("users/users.html", users=users, count=len(users))

@users_bp.route("/users")
@login_required
def users_list():
    users = User.query.all()
    return render_template("users/users.html", users=users, count=len(users))


@users_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed = bcrypt.generate_password_hash(form.password.data).decode("utf-8")
        user = User(username=form.username.data, email=form.email.data, password=hashed)
        db.session.add(user)
        db.session.commit()
        flash("Registration successful. Please login.", "success")
        return redirect(url_for("users.login"))
    return render_template("users/register.html", form=form, title="Register")

# @users_bp.route("/login", methods=["GET", "POST"])
# def login():
#     from app.forms import LoginForm
#     form = LoginForm()
#     if form.validate_on_submit():
#         user = User.query.filter_by(email=form.email.data).first()
#         if user and bcrypt.check_password_hash(user.password, form.password.data):
#             session["username"] = user.username
#             session["user_id"] = user.id
#             flash("Login successful!", "success")
#             return redirect(url_for("users.account"))
#         flash("Invalid email or password", "danger")
#     return render_template("users/login.html", form=form, title="Login")

from flask_login import login_user, current_user

@users_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("users.account"))
    from app.forms import LoginForm
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user)  # зберігає user.id в сесії
            flash("Login successful!", "success")
            return redirect(url_for("users.account"))
        flash("Invalid email or password", "danger")
    return render_template("users/login.html", form=form, title="Login")


@users_bp.route("/profile")
def profile():
    user = session.get("user")

    if not user:
        flash("Спочатку увійдіть у систему", "warning")
        return redirect(url_for("users.login"))
    cookies = request.cookies

    return render_template("users/profile.html", title="Profile", user=user, cookies=cookies  )

# @users_bp.route("/logout")
# def logout():
#     session.pop("user", None)
#     flash("Ви вийшли з системи", "info")
#     return redirect(url_for("users.login"))
from flask_login import logout_user, login_required

@users_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have successfully logged out.", "info")
    return redirect(url_for("users.login"))


@users_bp.route("/add-cookie", methods=["POST"])
def add_cookie():
    if "user" not in session:
        flash("Доступ заборонено", "danger")
        return redirect(url_for("users.login"))

    key = request.form.get("key")
    value = request.form.get("value")
    max_age = int(request.form.get("max_age", 60))

    resp = make_response(redirect(url_for("users.profile")))
    resp.set_cookie(key, value, max_age=max_age)
    flash("Cookie додано", "success")
    return resp

@users_bp.route("/delete-cookie/<key>")
def delete_cookie(key):
    resp = make_response(redirect(url_for("users.profile")))
    resp.delete_cookie(key)
    flash("Cookie видалено", "info")
    return resp

@users_bp.route("/theme/<mode>")
def set_theme(mode):
    resp = make_response(redirect(url_for("users.profile")))
    resp.set_cookie("theme", mode, max_age=3600)
    return resp
