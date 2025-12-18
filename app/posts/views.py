from flask import render_template, request, redirect, url_for, flash
from app.extensions import db
from app.posts import posts_bp
from app.posts.models import Post

@posts_bp.route("/")
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template("posts/index.html", title="Posts", posts=posts)

@posts_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title і Content є обов'язковими", "danger")
            return redirect(url_for("posts.create"))

        post = Post(title=title, content=content)
        db.session.add(post)
        db.session.commit()

        flash("Пост створено успішно", "success")
        return redirect(url_for("posts.index"))

    return render_template("posts/create.html", title="Create post")
