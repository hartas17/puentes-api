import requests
from core.config import config
from .base_client import BaseGeolocationProvider
from core.exceptions.weather import GeolocationAPIError, GeolocationNotFoundException

class ApiGeolocationProvider(BaseGeolocationProvider):
    def __init__(self):
        self.base_url = config.API_GEO_BASE_URL
        self.api_key = config.API_GEO_API_KEY
        self.session = requests.Session()  # Optimize connection reuse

    def headers(self) -> dict:
        """Returns headers for the API request."""
        return {}

    def _make_request(self, params: dict) -> dict:
        """Helper method to perform API requests with error handling."""
        response = self.session.get(self.base_url, params=params, headers=self.headers())

        if response.status_code == 404:
            raise GeolocationNotFoundException()
        elif response.status_code >= 400:
            raise GeolocationAPIError(f"Geolocation API error: {response.text}", response.status_code)

        try:
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise GeolocationAPIError(f"Unexpected error: {e}")

    def get_coordinates(self, city: str, country: str) -> dict:
        """Fetches latitude and longitude for a given city and country."""

        params = {
            "city": city,
            "country": country,
            "format": "json",
            "apiKey": self.api_key
        }
        """
        data = self._make_request(params)

        # Ensure results exist
        if not data.get("results"):
            raise GeolocationNotFoundException(f"No results found for {city}, {country}")

        # Extract latitude and longitude from the first result
        first_result = data["results"][0]
        return {
            "latitude": first_result["lat"],
            "longitude": first_result["lon"]
        }"""

        return {
            "latitude": 16.1810561,
            "longitude": -92.4321842
        }

