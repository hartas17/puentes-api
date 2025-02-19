from abc import ABC, abstractmethod
from typing import Dict, Optional

class BaseFlightProvider(ABC):
    """Abstract base class for flight data providers (e.g., AviationStack)."""

    @abstractmethod
    def get_flight_status(self, flight_number: str, airline: Optional[str] = None, date: Optional[str] = None) -> Dict:
        """Fetches the latest flight status based on flight number, airline, and date."""
        pass
