from flask import render_template, request, redirect, url_for
from app.users import users_bp

@users_bp.route("/hi/<name>")
def greetings(name):
    age = request.args.get("age")  # може бути None
    return render_template("users/hi.html", title="Greeting Page", name=name, age=age)

@users_bp.route("/admin")
def admin():
    # редірект на greetings з фіксованими параметрами
    return redirect(url_for("users.greetings", name="Administrator", age=45))
