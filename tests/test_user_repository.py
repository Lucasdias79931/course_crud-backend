from ..src.repositories.userRepository import UserRepository
from ..src.DTO.user_dto import User_save
from uuid import uuid4
import bcrypt

def test_save_user(app):
    repo = UserRepository()

    user = User_save(
        user_id=str(uuid4()),
        name="lucas",
        cpf=6485000550,
        password=bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        books=[]
    )

    saved = repo.save(user_dto=user)

    assert saved.name == "lucas"
    assert saved.cpf == 6485000550

