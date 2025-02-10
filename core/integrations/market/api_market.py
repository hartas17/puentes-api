import requests
from core.config import config
from .base_client import BaseMarketProvider
from core.exceptions.market import MarketAPIError, MarketNotFoundException
from core.integrations.market.market_parser import MarketDataParser


class ApiMarketProvider(BaseMarketProvider):
    def __init__(self):
        self.base_url = config.API_MARKET_BASE_URL
        self.api_key = config.API_MARKET_API_KEY
        self.session = requests.Session()

    def headers(self) -> dict:
        """Returns headers for the API request."""
        return {}

    def _make_request(self, params: dict) -> dict:
        """Helper method to perform API requests with error handling."""
        response = self.session.get(self.base_url, params=params, headers=self.headers())

        if response.status_code == 404:
            raise MarketNotFoundException()
        elif response.status_code >= 400:
            raise MarketAPIError(f"Market API error: {response.text}", response.status_code)

        try:
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise MarketAPIError(f"Unexpected error: {e}")

    def get_market_data(self, request_data: dict) -> dict:
        """Fetches market data based on the request parameters."""

        function_map = {
            "crypto": "CURRENCY_EXCHANGE_RATE",
            "forex": "CURRENCY_EXCHANGE_RATE",
            "stock": "TIME_SERIES_INTRADAY"
        }
        request_data_type = request_data["type"].value

        params = {
            "function": function_map[request_data_type],
            "apikey": self.api_key
        }

        if request_data_type in ["crypto", "forex"]:
            params["from_currency"] = request_data["base_currency"]
            params["to_currency"] = request_data["quote_currency"]
        elif request_data_type == "stock":
            params["symbol"] = request_data["base_currency"]
            params["interval"] = request_data.get("interval", "5min")  # Default to 5min

        raw_data = self._make_request(params)
        return MarketDataParser.parse(request_data_type, raw_data)
