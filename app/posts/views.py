from flask import render_template, request, redirect, url_for, flash
from app.extensions import db
from app.posts import posts_bp
from app.posts.models import Post
from app.products.models import Tag
from app.forms import PostForm

@posts_bp.route("")
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template("posts/all_posts.html", title="All posts", posts=posts)

@posts_bp.route("/create", methods=["GET", "POST"])
def create():
    form = PostForm()

    if form.validate_on_submit():
        post = Post(title=form.title.data.strip(), content=form.content.data.strip(),user_id=form.author_id.data)
        selected_ids = form.tags.data  # список id
        post.tags = Tag.query.filter(Tag.id.in_(selected_ids)).all()
        db.session.add(post)
        db.session.commit()

        flash("Post added successfully", "success")
        return redirect(url_for("posts.index"))

    if form.errors:
        flash("Помилка: перевірте введені дані", "danger")

    return render_template("posts/add_post.html", title="Add post", form=form)


@posts_bp.route("/<int:id>")
def detail(id: int):
    post = db.get_or_404(Post, id)
    return render_template("posts/detail_post.html", title=post.title, post=post)

@posts_bp.route("/<int:id>/update", methods=["GET", "POST"])
def update(id: int):
    post = db.get_or_404(Post, id)
    form = PostForm(obj=post) 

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
    post = db.get_or_404(Post, id)

    if request.method == "POST":
        db.session.delete(post)
        db.session.commit()
        flash("Post deleted successfully", "success")
        return redirect(url_for("posts.index"))

    return render_template("posts/delete_confirm.html", title="Confirm delete", post=post)
