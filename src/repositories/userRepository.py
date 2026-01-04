from sqlalchemy.exc import SQLAlchemyError
from ..DTO.user_dto import User_save, User_read
from ..models.user import User
from ..models.database import db


class UserRepository:

    def save(self, user_dto: User_save) -> User_read:
        try:
            user = User(
                user_id=user_dto.user_id,
                name=user_dto.name,
                cpf=user_dto.cpf,
                password=user_dto.password,
                role=user_dto.role
            )

            db.session.add(user)
            db.session.commit()

            return User_read(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                books=[]
            )

        except SQLAlchemyError as error:
            db.session.rollback()
            raise error
        except Exception as error:
            db.session.rollback()
            raise error

    def get_by_id(self, user_id: str) -> User_read | None:
        try:
            user = db.session.get(User, user_id)

            if not user:
                return None

            return User_read(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                books=[
                    book.title for book in user.books
                ]
            )

        except SQLAlchemyError as error:
            raise error
        
        except Exception as error:
            raise error

    def update(self, user_dto: User_save) -> User_read | None:
        try:
            user = db.session.get(User, user_dto.user_id)

            if not user:
                return None

            user.name = user_dto.name
            user.cpf = user_dto.cpf
            user.role = user_dto.role

            if user_dto.password:
                user.password = user_dto.password

            db.session.commit()

            return User_read(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                books=[book.title for book in user.books]
            )

        except SQLAlchemyError:
            db.session.rollback()
            raise
