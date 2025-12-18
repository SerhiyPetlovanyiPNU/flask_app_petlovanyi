from flask import render_template, request, redirect, url_for, flash
from app.extensions import db
from app.posts import posts_bp
from app.posts.models import Post
from app.forms import PostForm


# @posts_bp.route("/")
# def index():
#     posts = Post.query.order_by(Post.created_at.desc()).all()
#     return render_template("posts/index.html", title="Posts", posts=posts)

# @posts_bp.route("/create", methods=["GET", "POST"])
# def create():
#     if request.method == "POST":
#         title = request.form.get("title", "").strip()
#         content = request.form.get("content", "").strip()

#         if not title or not content:
#             flash("Title і Content є обов'язковими", "danger")
#             return redirect(url_for("posts.create"))

#         post = Post(title=title, content=content)
#         db.session.add(post)
#         db.session.commit()

#         flash("Пост створено успішно", "success")
#         return redirect(url_for("posts.index"))

#     return render_template("posts/create.html", title="Create post")


@posts_bp.route("")
def index():
    # /post  — список постів (поки просто всі)
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template("posts/all_posts.html", title="All posts", posts=posts)

@posts_bp.route("/create", methods=["GET", "POST"])
def create():
    form = PostForm()

    if form.validate_on_submit():
        post = Post(title=form.title.data.strip(), content=form.content.data.strip())
        db.session.add(post)
        db.session.commit()

        flash("Post added successfully", "success")
        return redirect(url_for("posts.index"))

    if form.errors:
        flash("Помилка: перевірте введені дані", "danger")

    return render_template("posts/add_post.html", title="Add post", form=form)


@posts_bp.route("/<int:id>")
def detail(id: int):
    # /post/<id> — деталі
    post = db.get_or_404(Post, id)
    return render_template("posts/detail_post.html", title=post.title, post=post)

@posts_bp.route("/<int:id>/update", methods=["GET", "POST"])
def update(id: int):
    post = db.get_or_404(Post, id)
    form = PostForm(obj=post)  # ✅ автозаповнення

    if form.validate_on_submit():
        post.title = form.title.data.strip()
        post.content = form.content.data.strip()
        db.session.commit()

        flash("Post updated successfully", "success")
        return redirect(url_for("posts.detail", id=id))

    if form.errors:
        flash("Помилка: перевірте введені дані", "danger")

    return render_template("posts/add_post.html", title="Edit post", form=form, post=post)


@posts_bp.route("/<int:id>/delete", methods=["GET", "POST"])
def delete(id: int):
    # /post/<id>/delete — підтвердження (GET) + видалення (POST)
    post = db.get_or_404(Post, id)

    if request.method == "POST":
        db.session.delete(post)
        db.session.commit()
        flash("Post deleted successfully", "success")
        return redirect(url_for("posts.index"))

    return render_template("posts/delete_confirm.html", title="Confirm delete", post=post)
