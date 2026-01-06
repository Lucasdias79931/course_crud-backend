from pydantic import BaseModel
from typing import List, Optional
from ..enums.enums import Role, Status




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
