from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False)
    firstname: Mapped[str] = mapped_column(String(50))
    lastname: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(
        String(120), unique=True, nullable=False)
    posts = db.relationship("Post", back_populates="user")
    comments = db.relationship("Comment", back_populates="author")
    favorites = db.relationship("Favorite", back_populates="user")


class Post(db.Model):
    __tablename__ = "post"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        db.ForeignKey("user.id"), nullable=False)
    user = db.relationship("User", back_populates="posts")
    comments = db.relationship("Comment", back_populates="post")


class Comment(db.Model):
    __tablename__ = "comment"

    id: Mapped[int] = mapped_column(primary_key=True)
    comment_text: Mapped[str] = mapped_column(String(300), nullable=False)
    author_id: Mapped[int] = mapped_column(
        db.ForeignKey("user.id"), nullable=False)
    post_id: Mapped[int] = mapped_column(
        db.ForeignKey("post.id"), nullable=False)
    author = db.relationship("User", back_populates="comments")
    post = db.relationship("Post", back_populates="comments")


class Character(db.Model):
    __tablename__ = "character"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    race: Mapped[str] = mapped_column(String(50))
    quote: Mapped[str] = mapped_column(String(255))
    favorites = db.relationship("Favorite", back_populates="character")


class Place(db.Model):
    __tablename__ = "place"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(String(255))
    quote: Mapped[str] = mapped_column(String(255))
    favorites = db.relationship("Favorite", back_populates="place")


class Favorite(db.Model):
    __tablename__ = "favorite"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        db.ForeignKey("user.id"), nullable=False)
    character_id: Mapped[int] = mapped_column(
        db.ForeignKey("character.id"), nullable=True)
    place_id: Mapped[int] = mapped_column(
        db.ForeignKey("place.id"), nullable=True)
    user = db.relationship("User", back_populates="favorites")
    character = db.relationship("Character", back_populates="favorites")
    place = db.relationship("Place", back_populates="favorites")
