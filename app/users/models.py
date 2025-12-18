from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from flask_login import UserMixin

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)

    # 1 User -> many Posts (додамо на кроці 3, але можна одразу)
    posts: Mapped[list["Post"]] = relationship(back_populates="user", cascade="all, delete-orphan")
