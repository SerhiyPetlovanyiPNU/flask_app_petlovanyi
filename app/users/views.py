from flask import render_template, request, redirect, url_for, flash, session, make_response
from app.users import users_bp
from app.forms import LoginForm

@users_bp.route("/hi/<name>")
def greetings(name):
    age = request.args.get("age")  # може бути None
    return render_template("users/hi.html", title="Greeting Page", name=name, age=age)

@users_bp.route("/admin")
def admin():
    # редірект на greetings з фіксованими параметрами
    return redirect(url_for("users.greetings", name="Administrator", age=45))

@users_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        if form.username.data == "admin" and form.password.data == "1234":
            session["user"] = form.username.data
            session["last_form"] = form.data
            flash(
                f"Вхід успішний. Remember: {form.remember.data}",
                "success"
            )
            return redirect(url_for("users.profile"))

        flash("Невірні дані", "danger")
        return redirect(url_for("users.login"))

    return render_template("users/login.html", title="Login", form=form)

@users_bp.route("/profile")
def profile():
    user = session.get("user")

    if not user:
        flash("Спочатку увійдіть у систему", "warning")
        return redirect(url_for("users.login"))
    cookies = request.cookies

    return render_template("users/profile.html", title="Profile", user=user, cookies=cookies  )

@users_bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("Ви вийшли з системи", "info")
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
