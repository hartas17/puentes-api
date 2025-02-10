from abc import ABC, abstractmethod
from typing import Dict

class BaseMarketProvider(ABC):
    """Abstract base class for market data providers (crypto, forex, stocks)."""

    @abstractmethod
    def get_market_data(self, request_data: Dict[str, str]) -> Dict:
        """Fetches market data based on the request parameters."""
        pass