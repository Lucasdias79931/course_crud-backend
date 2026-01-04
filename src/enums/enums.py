from enum import Enum


class Status(Enum):
    isActive = 1
    notActive = 2
    pending = 3


class Visualization(Enum):
    public = 1
    private = 2

class Role(Enum):
    ADM = 1
    Normal = 2