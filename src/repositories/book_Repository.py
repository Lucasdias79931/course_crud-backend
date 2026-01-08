from sqlalchemy.exc import SQLAlchemyError
from ..DTO.user_dto import UserSave, UserRead
from ..models.user import User
from ..models.book import Book
from ..models.database import db
from ..DTO.book_dto import Book_dto
from .repository import Repository
import traceback

class book_Repository(Repository[Book, Book_dto,Book_dto]):
    
    def save(self, book_dto:Book_dto)->Book_dto:
        try:
            book = Book(
                book_id = book_dto.book_id,
                
            )

        except SQLAlchemyError:
            db.session.rollback()
            traceback.print_exc()
            raise Exception
        
        
        except Exception:
            db.session.rollback()
            traceback.print_exc()
            raise