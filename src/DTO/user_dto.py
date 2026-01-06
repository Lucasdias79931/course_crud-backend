from pydantic import BaseModel
from typing import List, Optional
from enum import Enum


class Role(Enum):
    ADMIN = "ADMIN"
    USER = "USER"

class Status(Enum):
    ACTIVE = "ACTIVE"
    NOT_ACTIVE = "NOT_ACTIVE"
    PENDING = "PENDING"


class UserSave(BaseModel):
    user_id: Optional[str] = None
    name: str
    password: str
    cpf: int
    books: List[str]
    role: Role
    status: Optional[Status] = None


class UserRead(BaseModel):
    user_id: str
    name: str
    cpf: int
    books: List[str]
    role: Role
    status: Status


    class Config:
        use_enum_values = True
