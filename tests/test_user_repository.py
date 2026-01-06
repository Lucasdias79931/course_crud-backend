from ..src.repositories.user_Repository import UserRepository
from ..src.DTO.user_dto import UserSave, Role, Status
from uuid import uuid4
from faker import Faker
import bcrypt
import random

f = Faker('pt-br')

user_ojects_to_test = [UserSave(
        user_id=str(uuid4()),
        name="lucas",
        cpf=6485000550,
        password=bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        books=[],
        role=Role.ADMIN,
        status=Status.ACTIVE
    )]

user_ojects_to_test.extend([
    UserSave(
        user_id=str(uuid4()),
        name=f.name(),
        cpf=int(f.cpf().replace('.','').replace('-','')),
        password=bcrypt.hashpw(str(uuid4()).encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        books=[],
        status=Status.ACTIVE,
        role=random.choice([Role.ADMIN,Role.USER])
    )
    for _ in range(50)
])

def test_save_user(app):
    repo = UserRepository()

    saved = repo.save(user_dto=user_ojects_to_test[0])

    assert saved.name == "lucas"
    assert saved.cpf == 6485000550

def test_get_by_id(app):
    repo = UserRepository()

    saved = repo.save(user_dto=user_ojects_to_test[0])


    assert saved.name == "lucas"
    assert saved.cpf == 6485000550


    user = repo.get_by_id(user_id=user_ojects_to_test[0].user_id)


    assert user.name == "lucas"
    assert user.cpf == 6485000550

def test_get_all(app):
    repo = UserRepository()

    for user in user_ojects_to_test:
        _ = repo.save(user) 

    users = repo.get_all()

    for UserSave, user_load in zip(user_ojects_to_test, users):
        assert UserSave.name == user_load.name
        assert UserSave.user_id == user_load.user_id

def test_delete(app):
    
    repo = UserRepository()

    saved = repo.save(user_dto=user_ojects_to_test[0])

    repo.delete(cpf=saved.cpf)

    user = repo.get_by_id(user_id=saved.user_id)

    assert user.status == Status.NOT_ACTIVE.value
    

    




 