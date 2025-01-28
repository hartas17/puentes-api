from enum import Enum


class BaseEnum(Enum):
    @classmethod
    def list(cls):
        """Returns a list of all the enum values."""
        return [e.value for e in cls]
