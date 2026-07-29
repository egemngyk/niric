from enum import Enum, auto
from dataclasses import dataclass


class InitStatus(Enum):
    SUCCESS = auto()
    ALREADY_EXISTS = auto()
    INVALID_WORKSPACE = auto()
    OK = auto()


@dataclass(slots=True)
class InitResult:
    status: InitStatus