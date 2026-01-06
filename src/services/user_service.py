from ..DTO.user_dto import UserRead, UserSave
from uuid import uuid4
from ..repositories.user_Repository import UserRepository
from ..exeptions.userExeptions import CPFAlreadyExists

class User_Service:
    def __init__(self):
        self.repo = UserRepository()
    

    def create_user(self, user:UserSave)->UserRead:
       
        if self.repo.search_cpf(user.cpf):
            raise CPFAlreadyExists(user.cpf)
        user.user_id = user.user_id or str(uuid4())
    
        return self.repo.save(user_dto=user)

    def get_by_id(self, user_id:str)->UserRead:
        if not user_id:
            raise ValueError("User id must be sent")
        
        return self.repo.get_by_id(user_id=user_id)
    
    def get_all(self)->list[UserRead]:

        return self.repo.get_all()
    
    def delete(self, cpf)->None:

        if not cpf:
            raise ValueError("User cpf must be sent") 
        self.repo.delete(cpf=cpf)