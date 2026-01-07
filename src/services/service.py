from abc import ABC, abstractmethod
from typing import TypeVar, Generic, List, Optional

TModel = TypeVar("TModel")      # SQLAlchemy model
TCreateDTO = TypeVar("TCreateDTO")  # DTO for creating/updating
TReadDTO = TypeVar("TReadDTO")      # DTO for reading


class Service(ABC, Generic[TCreateDTO, TReadDTO]):

    def create(self, dto: TCreateDTO)->TReadDTO:
        pass

    def get_by_id(self, entity_id: str)->Optional[TReadDTO]:
        pass

    def get_all(self)->Optional[List[TReadDTO]]:
        pass 

    def delete(self,entity_id:str)->None:
        pass