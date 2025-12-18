import logging
from flask import render_template, redirect, url_for, flash
from app.forms import ContactForm
from app.main import main_bp

logging.basicConfig(
    filename="contact.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s"
)

@main_bp.route("/")
@main_bp.route("/resume")
def resume():
    return render_template("resume.html", title="Резюме")

@main_bp.route("/contacts")
def contacts():
    return redirect(url_for("main.contact"))

@main_bp.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()

    if form.validate_on_submit():
        flash("Повідомлення успішно відправлено", "success")
        return redirect(url_for("main.contact"))

    return render_template("contacts.html", title="Contact", form=form)
