from typing import Any, Dict
from app.topic.schemas.topic import TopicWeatherProcessor
from core.integrations.weather.api_geolocation import ApiGeolocationProvider
from core.integrations.weather.api_weather import ApiWeatherProvider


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