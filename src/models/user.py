from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, BigInteger, Enum
from uuid import uuid4
from src.models.database import db
from src.enuns.enuns import Status


class User(db.Model):
    __tablename__ = "user"

    user_id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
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

    books: Mapped[list["Book"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )
