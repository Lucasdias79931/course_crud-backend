from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, BigInteger, Enum as SQLEnum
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

    name: Mapped[str] = mapped_column(String(200), nullable=False, unique=False)
    cpf: Mapped[int] = mapped_column(BigInteger, nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(200), nullable=False)
    role: Mapped[str] = mapped_column(
            SQLEnum(
                "ADMIN",
                "USER",
                name="role",
                native_enum=True
            ),
            nullable=False
        )

    status: Mapped[str] = mapped_column(
        SQLEnum(
            "ACTIVE",
            "NOT_ACTIVE",
            "PENDING",
            name="status",
            native_enum=True
        ),
        nullable=False
    )

    books: Mapped[list["Book"]] = relationship(
        "Book",
        back_populates="user",
        cascade="all, delete-orphan"
    )
