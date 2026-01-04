from ..DTO.user_dto import User_save, User_read
from sqlalchemy import select, update, exc
from flask_sqlalchemy import session
from ..models.user import User
from ..models.database import db
import traceback


class userRepository:

    def save(self,user:User_save)->User_read:
        try:
            user = User(
                user_id=user.user_id
                name = user.name,
                cpf=user.cpf,
                cpf=user.cpf,
                books=user.books,
                password=user.password

            )
            db.session.add(user)
            db.session.commit()


            
            return User_read(
                user.user_id,
                name=user.name,
                cpf=user.cpf,
                books=user.books
            )
        except exc.SQLAlchemyError as error:
            db.session.rollback()
            traceback.print_exc()
            raise error
        
        except Exception as error:
            db.session.rollback()
            traceback.print_exc()
            raise error
    
    def get_user_by_id(self,user_id:str)->User_read:
        ...