from dataclasses import dataclass
from enum import Enum

@dataclass
class User_save:
    user_id:str 
    name:str
    password:str
    cpf:int
    books:list
    role:Enum

@dataclass 
class User_read:
    user_id:str 
    name:str
    cpf:int
    books:list
    role:Enum