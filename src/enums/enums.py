from enum import Enum


class Status(Enum):
    ACTIVE = "ACTIVE"
    NOT_ACTIVE = "NOT_ACTIVE"
    PENDING = "PENDING"


class Visualization(str, Enum):
    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

class Role(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"
