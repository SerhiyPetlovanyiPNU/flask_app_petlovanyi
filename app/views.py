from flask import render_template
from app import app
import logging
from flask import render_template, redirect, url_for, flash
from app.forms import ContactForm

logging.basicConfig(
    filename="contact.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s"
)

@app.route("/")
@app.route("/resume")
def resume():
    return render_template("resume.html", title="Резюме")

@app.route("/contacts")
def contacts():
     return redirect(url_for("contact"))


@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()

    if form.validate_on_submit():
        flash("Повідомлення успішно відправлено", "success")
        return redirect(url_for("contact"))

    return render_template("contacts.html", title="Contact", form=form)
