from pydantic import BaseModel
from typing import Optional, List
from ..enums.enums import Visualization, Status

class Book_dto(BaseModel):
    book_id:Optional[str] 
    title:str
    visualization:Visualization
    status:Optional[Status]
    user:str
    authors:List[str]