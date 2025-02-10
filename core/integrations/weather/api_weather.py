import requests
import arrow

from app.weather.schemas.weather import LocationSchema, WeatherOptionsSchema
from core.config import config
from .base_client import BaseWeatherProvider
from core.exceptions.weather import WeatherBadRequestException, WeatherUnauthorizedException, WeatherNotFoundException, \
    WeatherAPIServiceException
from core.integrations.weather.weather_parse import StormGlassWeatherParser


class ApiWeatherProvider(BaseWeatherProvider):
    def __init__(self):
        self.base_url = config.API_WEATHER_BASE_URL
        self.api_key = config.API_WEATHER_API_KEY
        self.session = requests.Session()

    def headers(self) -> dict:
        return {
            "Authorization": self.api_key
        }

    def _make_request(self, params: dict) -> dict:
        """Helper method to perform API requests with error handling."""
        response = self.session.get(self.base_url, params=params, headers=self.headers())

        # Handle specific HTTP status codes
        if response.status_code == 400:
            raise WeatherBadRequestException()
        elif response.status_code == 401:
            raise WeatherUnauthorizedException()
        elif response.status_code == 404:
            raise WeatherNotFoundException()
        elif response.status_code >= 500:
            raise WeatherAPIServiceException()

        try:
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise WeatherAPIServiceException(f"Unexpected error: {e}")

    def get_weather(self, location: LocationSchema, options: WeatherOptionsSchema) -> dict:
        """Fetches weather data based on location and options."""

        params = {
            "lat": location.latitude,
            "lng": location.longitude,
            "start": arrow.now().floor("day").to("UTC").timestamp(),
            "end": arrow.now().ceil("day").to("UTC").timestamp(),
            "source": "noaa",
            "params": self._get_requested_params(options)
        }

        raw_data = self._make_request(params)  # Fetch raw data
        return StormGlassWeatherParser.parse(raw_data)  # Parse and return clean data

    def _get_requested_params(self, options: WeatherOptionsSchema) -> str:
        """Mapp api info"""
        available_params = {
            "temperature": "airTemperature"
        }

        options_dict = options.dict()

        requested = [available_params[key] for key in options_dict if options_dict[key] and key in available_params]
        return ",".join(requested) if requested else "airTemperature"

