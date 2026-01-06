from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Enum
from .database import db
from uuid import uuid4
from .author_book_ralation import autor_book_relation
from ..enums.enums import Visualization

class Book(db.Model):
    __tablename__ = "Book"

    book_id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
        unique=True,
        nullable=False
    )
    visualization: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)

    user_id: Mapped[str] = mapped_column(
        ForeignKey("User.user_id"),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="books")

    authors: Mapped[list["Author"]] = relationship(
        'Author',
        secondary=autor_book_relation,
        back_populates="books"
    )
