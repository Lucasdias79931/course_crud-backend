from ..DTO.user_dto import User_read, User_save
from uuid import uuid4
from ..repositories.user_Repository import UserRepository
from flask import jsonify, make_response

class User_Service:
    def __init__(self):
        self.repo = UserRepository()
    

    def crate_user(self, user:User_save)->User_read:
        user.user_id = user.user_id or str(uuid4())

        return self.repo.save(user=user)

        
