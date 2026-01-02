from sqlalchemy.orm import  mapped_column
from sqlalchemy import String, ForeignKey, Table, Column
from .database import db



autor_book_relation = Table(
    "autor_book_relation",
    db.metadata,
    Column("book_id", ForeignKey("Book.book_id"),primary_key=True),
    Column("autor_id", ForeignKey("Author.author_id"),primary_key=True)
)