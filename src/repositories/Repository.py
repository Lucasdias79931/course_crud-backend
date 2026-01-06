from abc import ABC, abstractmethod
from typing import TypeVar, Generic, List, Optional

TModel = TypeVar("TModel")      # SQLAlchemy model
TCreateDTO = TypeVar("TCreateDTO")  # DTO for creating/updating
TReadDTO = TypeVar("TReadDTO")      # DTO for reading

class Repository(ABC, Generic[TModel, TCreateDTO, TReadDTO]):
    """
    Abstract base class for a repository.

    This class defines a standard interface for CRUD operations
    that can be implemented for any entity/model.
    """

    @abstractmethod
    def save(self, dto: TCreateDTO) -> TReadDTO:
        """
        Save a new entity in the database.

        Args:
            dto (TCreateDTO): Data transfer object containing entity data.

        Returns:
            TReadDTO: DTO representing the saved entity.
        """
        pass

    @abstractmethod
    def get_by_id(self, entity_id: str) -> Optional[TReadDTO]:
        """
        Retrieve an entity by its unique identifier.

        Args:
            entity_id (str): Unique identifier of the entity.

        Returns:
            Optional[TReadDTO]: DTO of the entity if found, else None.
        """
        pass

    @abstractmethod
    def update(self, dto: TCreateDTO) -> Optional[TReadDTO]:
        """
        Update an existing entity in the database.

        Args:
            dto (TCreateDTO): DTO containing updated entity information.

        Returns:
            Optional[TReadDTO]: DTO of the updated entity if successful, else None.
        """
        pass

    @abstractmethod
    def delete(self, entity_id: str) -> None:
        """
        Delete or deactivate an entity by its unique identifier.

        Args:
            entity_id (str): Unique identifier of the entity.

        Notes:
            This could perform a soft delete by updating a status field.
        """
        pass

    @abstractmethod
    def get_all(self) -> List[TReadDTO]:
        """
        Retrieve all active entities.

        Returns:
            List[TReadDTO]: List of DTOs representing all active entities.
        """
        pass

    