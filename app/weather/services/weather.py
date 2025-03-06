import logging
from typing import Any, Dict
from app.topic.schemas.topic import TopicWeatherProcessor
from app.weather.schemas.weather import LocationSchema, WeatherOptionsSchema
from core.integrations.weather.api_geolocation import ApiGeolocationProvider
from core.integrations.weather.api_weather import ApiWeatherProvider

logger = logging.getLogger(__name__)


class WeatherProcessor(TopicWeatherProcessor):
    async def process(self) -> Dict[str, Any]:
        """Processes weather data based on the request filters."""

        location = self.filter_data.location  # Get location data
        options = self.filter_data.options or {}  # Get additional options

        # Initialize the weather API client
        provider = ApiWeatherProvider()

        # If only city & country are provided, fetch latitude & longitude from a geolocation API
        if "latitude" not in location or "longitude" not in location:
            geolocation_provider = ApiGeolocationProvider()
            coordinates = geolocation_provider.get_coordinates(location.city, location.country)
            location.latitude = coordinates["latitude"]
            location.longitude = coordinates["longitude"]

            # Fetch weather data
        weather_info = provider.get_weather(location, options)
        return weather_info

    @staticmethod
    def validate_data(params: dict) -> dict:
        """Ensures that either (latitude, longitude) or (city, country) is provided."""
        if not params:
            raise ValueError("Location data is required.")

        if "latitude" in params and "longitude" in params:
            return {"latitude": params["latitude"], "longitude": params["longitude"]}

        if "city" in params and "country" in params:
            geolocation_provider = ApiGeolocationProvider()
            coordinates = geolocation_provider.get_coordinates(params["city"], params["country"])
            return {"latitude": coordinates["latitude"], "longitude": coordinates["longitude"]}

        raise ValueError("Either (city and country) or (latitude and longitude) must be provided.")

    @staticmethod
    def get_data(params: dict) -> float:
        """Fetches weather data and extracts the temperature value."""
        validated_location = WeatherProcessor.validate_data(params)
        provider = ApiWeatherProvider()
        location_schema = LocationSchema(**validated_location)
        options = {
                    "forecast": True,
                    "current": True,
                    "hourly": False,
                    "alerts": True
                }
        option_schema = WeatherOptionsSchema(**options)
        weather_info = provider.get_weather(location_schema, option_schema)

        logger.info(f"🔹 Valor obtenido para weather: {weather_info}")

        # Extract the latest temperature data
        latest_entry = weather_info.get("temperature", [{}])[-1]  # Get the last available entry
        return latest_entry.get("value", None)