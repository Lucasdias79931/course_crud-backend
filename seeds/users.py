from src.app import create_app
from src.repositories.user_Repository import UserRepository
from src.enums.enums import Role, Status
from src.DTO.user_dto import UserSave
from sqlalchemy import exc
from uuid import uuid4
import bcrypt
import traceback

app = create_app()


user = UserSave(
        user_id=str(uuid4()),
        name="lucas",
        cpf=6485000550,
        role=Role.ADMIN,
        password=bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        books=[]
    )
try:
    with app.app_context():
        repo = UserRepository()

        saved = repo.save(user_dto=user)
        print("Adm created sucessfully")

        normal_saved = repo.save(
            UserSave(
                user_id=str(uuid4()),
                name = "fab",
                books=[],
                password=bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
                cpf=34254622413,
                role=Role.USER
            )
        )

        print("Normal user created sucessfully")

except exc.SQLAlchemyError as error:
    traceback.print_exc()

except Exception as error:
    traceback.print_exc()

