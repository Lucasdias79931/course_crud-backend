from sqlalchemy.exc import SQLAlchemyError
from ..DTO.user_dto import UserSave, UserRead
from ..models.user import User
from ..models.book import Book
from ..models.database import db
from ..DTO.book_dto import book_dto


class book_Repository:
    pass