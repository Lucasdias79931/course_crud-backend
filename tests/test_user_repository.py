from ..src.repositories.user_Repository import UserRepository
from ..src.DTO.user_dto import User_save
from ..src.enums.enums import Role
from uuid import uuid4
import bcrypt

user_oject_to_tost = User_save(
        user_id=str(uuid4()),
        name="lucas",
        cpf=6485000550,
        password=bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        books=[],
        role=Role.ADM
    )

def test_save_user(app):
    repo = UserRepository()

    saved = repo.save(user_dto=user_oject_to_tost)

    assert saved.name == "lucas"
    assert saved.cpf == 6485000550

def test_get_by_id(app):
    repo = UserRepository()

    saved = repo.save(user_dto=user_oject_to_tost)


    assert saved.name == "lucas"
    assert saved.cpf == 6485000550


    user = repo.get_by_id(user_id=user_oject_to_tost.user_id)


    assert user.name == "lucas"
    assert user.cpf == 6485000550