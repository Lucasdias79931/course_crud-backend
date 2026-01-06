from ..src.services.user_service import User_Service
from ..src.DTO.user_dto import UserSave, UserRead, Role, Status
from uuid import uuid4
import bcrypt

user_oject_to_test = UserSave(
        user_id=str(uuid4()),
        name="lucas",
        cpf=6485000550,
        password=bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        books=[],
        role=Role.ADMIN,
        status=Status.ACTIVE
    )




def test_create_user(app):
    service = User_Service()
    saved = service.create_user(user_oject_to_test)


    assert saved.name == "lucas"
    assert saved.cpf == 6485000550
    assert saved.user_id == user_oject_to_test.user_id
    assert saved.role == user_oject_to_test.role


def test_get_by_id(app):
    service = User_Service()
    saved = service.create_user(user_oject_to_test)

    user = service.get_by_id(user_id=saved.user_id)

    assert user.user_id == saved.user_id
    assert user.cpf == saved.cpf
    assert user.role.value == saved.role.value
    for user_book, saved_book in zip(user.books,saved.books):
        assert user_book == saved_book
