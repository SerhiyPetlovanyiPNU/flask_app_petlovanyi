from datetime import datetime
from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey


from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String

post_tags = db.Table(
        "post_tags",
        db.Column("post_id", db.Integer, db.ForeignKey("posts.id"), primary_key=True),
        db.Column("tag_id", db.Integer, db.ForeignKey("tags.id"), primary_key=True),
    )




class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="posts")
    
    tags = db.relationship("Tag", secondary=post_tags, backref="posts")

    def __repr__(self) -> str:
        return f"<Post id={self.id} title={self.title!r}>"
