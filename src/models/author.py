from sqlalchemy import String, Integer, Enum
from sqlalchemy.orm import mapped_column, Mapped, relationship
from .author_book_ralation import autor_book_relation

from .database import db
from uuid import uuid4

class Author(db.Model):
    __tablename__ = "Author"

    author_id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4())
    )

    name: Mapped[str] = mapped_column(String(200), nullable=False)

    books: Mapped[list["Book"]] = relationship(
        'Book',
        secondary=autor_book_relation,
        back_populates="authors"
    )


