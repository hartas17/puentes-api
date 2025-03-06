from enum import Enum

class FlightStatusEnum(Enum):
    SCHEDULED = 1
    ACTIVE = 2
    LANDED = 3
    CANCELLED = 4
    INCIDENT = 5
    DIVERTED = 6

    @classmethod
    def get_value(cls, status: str):
        """Returns the numeric value of a flight status or raises an error."""
        return cls.__members__.get(status.upper(), None)
