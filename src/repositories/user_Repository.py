from sqlalchemy.exc import SQLAlchemyError
from ..DTO.user_dto import UserSave, UserRead
from ..models.user import User
from ..models.database import db
from sqlalchemy import select, exists, text
from ..enums.enums import Role, Status
from .repository import Repository
import traceback

class UserRepository(Repository[User,UserSave,UserRead]):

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
            traceback.print_exc()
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
            traceback.print_exc()
            raise Exception
        
        except Exception as error:
            raise error
    def search_cpf(self,cpf:int)->bool:
        try:
            query = text("SELECT EXISTS(SELECT 1 FROM User WHERE cpf = :cpf)")
            result = db.session.execute(query, {"cpf": cpf}).scalar()
            return result
        except SQLAlchemyError as error:
            traceback.print_exc()
        
        except Exception as error:
            raise error
        
    def get_all(self) -> UserRead | None:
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
            traceback.print_exc()
            raise Exception
        
        except Exception as error:
            raise error

    def update(self, user_dto: UserSave) -> UserRead | None:
        try:
            user = db.session.get(User, user_dto.user_id)

            if not user:
                return None

            if user_dto.cpf != user.cpf:
                cpf_exists = db.session.scalar(
                    select(User.user_id)
                    .where(
                        User.cpf == user_dto.cpf,
                        User.user_id != user.user_id
                    )
                )

                if cpf_exists:
                    raise ValueError("CPF is already registered to other user.")

            user.name = user_dto.name
            user.cpf = user_dto.cpf
            user.role = user_dto.role.value

            if user_dto.password:
                user.password = user_dto.password

            db.session.commit()

            return UserRead(
                user_id=user.user_id,
                name=user.name,
                cpf=user.cpf,
                role=user.role,
                status=user.status,
                books=[book.title for book in user.books]
            )

        except SQLAlchemyError:
            db.session.rollback()
            traceback.print_exc()
            raise Exception

        except ValueError:
            db.session.rollback()
            raise

        
    
    def delete(self, cpf:int)->None:
        try:
            user = db.session.query(User).filter(User.cpf == cpf).first()

            if not user:
                raise ValueError(f"User with id {cpf}, not found")
            
            user.status = Status.NOT_ACTIVE.value

            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            traceback.print_exc()
            raise Exception

