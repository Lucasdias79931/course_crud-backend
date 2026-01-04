from dataclasses import dataclass


@dataclass
class User_save:
    user_id:str 
    name:str
    password:str
    cpf:int
    books:list

@dataclass 
class User_read:
    user_id:str 
    name:str
    cpf:int
    books:list