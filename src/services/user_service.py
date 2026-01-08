from ..DTO.user_dto import UserRead, UserSave
from uuid import uuid4
from ..repositories.user_Repository import UserRepository
from ..exeptions.userExeptions import CPFAlreadyExists
from .service import Service
import bcrypt

class User_Service(Service[UserSave,UserRead]):
    def __init__(self):
        self.repo = UserRepository()
    

    def create(self, user:UserSave)->UserRead:
       
        if self.repo.search_cpf(user.cpf):
            raise CPFAlreadyExists(user.cpf)
        
        password_hash = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        user.password = password_hash
        user.user_id = user.user_id or str(uuid4())
    
        return self.repo.save(user_dto=user)

    def update(self, user: UserSave)->UserRead:
        
        if user.password:
            user.password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        return self.repo.update(user_dto=user)
    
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