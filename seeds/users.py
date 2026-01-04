from ..src.app import create_app
from ..src.repositories.userRepository import UserRepository
from ..src.DTO.user_dto import User_save, User_read
from ..src.models.database import db
from sqlalchemy import exc
import traceback

app = create_app()

try:
    with app.app_context():
        ...

except exc.SQLAlchemyError as error:
    db.session.rollback()
    traceback.print_exc()


