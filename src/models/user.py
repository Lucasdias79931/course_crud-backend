from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, BigInteger, Enum
from uuid import uuid4
from .database import db
from ..enums.enums import Status,Role


class User(db.Model):
    __tablename__ = "User"

    user_id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        unique=True,
        nullable=False
    )

    name: Mapped[str] = mapped_column(String(200), nullable=False, unique=True)
    cpf: Mapped[int] = mapped_column(BigInteger, nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[Status] = mapped_column(
        Enum(Status),
        nullable=False,
        default=Status.isActive
    )
    role: Mapped[Role] = mapped_column(
        Enum(Role),
        nullable=False
    )
    books: Mapped[list["Book"]] = relationship(
        "Book",
        back_populates="user",
        cascade="all, delete-orphan"
    )
