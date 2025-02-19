import requests
from core.config import config
from .base_client import BaseSportProvider
from core.exceptions.sport import SportAPIError, SportNotFoundException
from core.integrations.sport.sport_parse import SportDataParser

class ApiSportProvider(BaseSportProvider):
    def __init__(self, provider_name: str, sport:str):
        self.provider_name = provider_name
        self.api_key = config.API_SPORT_API_KEY
        self.sport = sport
        self.base_url = config.API_SPORT_BASE_URL + self._get_sport_url()
        self.session = requests.Session()

    def headers(self) -> dict:
        """Returns headers for the API request."""
        return {
            "Accept": "application/json"
        }

    def _get_sport_url(self) -> str:
        """Returns the base URL based on the sport type."""
        base_urls = {
            "basketball": "/basketball/trial/v4/en",
            "baseball": "/baseball/trial/v2/en",
            "f1": ""
        }
        return base_urls.get(self.sport, "")

    def headers(self) -> dict:
        """Returns headers for the API request."""
        return {}

    def _make_request(self, endpoint: str, params: dict = None) -> dict:
        """Helper method to perform API requests with error handling."""
        if not self.base_url:
            raise ValueError(f"Unsupported sport '{self.sport}' for Sportradar.")

        url = f"{self.base_url}{endpoint}"
        params = params or {}
        params["api_key"] = self.api_key  # Add API key to request

        response = self.session.get(url, params=params, headers=self.headers())

        if response.status_code == 404:
            raise SportNotFoundException()
        elif response.status_code >= 400:
            raise SportAPIError(f"Sport API error: {response.text}", response.status_code)

        try:
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise SportAPIError(f"Unexpected error: {e}")

    def get_team_info(self, sport: str, team: str, league: str = None) -> dict:
        """Fetches team information for NBA or MLB."""
        if not league:
            raise ValueError("League must be provided for NBA and MLB.")

        return self._make_request(f"/competitions/{league}/teams/{team}")
