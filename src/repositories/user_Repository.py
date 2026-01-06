from sqlalchemy.exc import SQLAlchemyError
from ..DTO.user_dto import UserSave, UserRead
from ..models.user import User
from ..models.database import db
from sqlalchemy import select, exists, text
from ..enums.enums import Role, Status

class UserRepository:

    def save(self, user_dto: UserSave) -> UserRead:
        try:
            user = User(
                user_id=user_dto.user_id,
                name=user_dto.name,
                cpf=user_dto.cpf,
                password=user_dto.password,
                role=user_dto.role.value,
                status=Status.ACTIVE.value
            )




            db.session.add(user)
            db.session.commit()

            return UserRead(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                status=user.status,
                books=[]
            )

        except SQLAlchemyError as error:
            db.session.rollback()
            raise error
        except Exception as error:
            db.session.rollback()
            raise error

    def get_by_id(self, user_id: str) -> UserRead | None:
        try:
            user = db.session.get(User, user_id)

            if not user:
                return None

            return UserRead(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                status=user.status,
                books=[
                    book.title for book in user.books
                ]
            )

        except SQLAlchemyError as error:
            raise error
        
        except Exception as error:
            raise error
    def search_cpf(self,cpf:int)->bool:
        try:
            query = text("SELECT EXISTS(SELECT 1 FROM User WHERE cpf = :cpf)")
            result = db.session.execute(query, {"cpf": cpf}).scalar()
            return result
        except SQLAlchemyError as error:
            raise error
        
        except Exception as error:
            raise error
    def get_all_users(self) -> UserRead | None:
        try:
            users = db.session.scalars(
                select(
                    User
                ).where(User.status==Status.ACTIVE.value)
            ).all()

            
            return [UserRead(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                status=user.status,
                books=[
                    book.title for book in user.books
                ]) for user in users]
           
        except SQLAlchemyError as error:
            raise error
        
        except Exception as error:
            raise error

    def update(self, user_dto: UserSave) -> UserRead | None:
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

            return UserRead(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                books=[book.title for book in user.books]
            )

        except SQLAlchemyError:
            db.session.rollback()
            raise
