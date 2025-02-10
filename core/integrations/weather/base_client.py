from abc import ABC, abstractmethod

class BaseWeatherProvider(ABC):
    @abstractmethod
    def get_weather(self, location: dict, options: dict) -> dict:
        """Fetches weather data based on location and selected options."""
        pass

class BaseGeolocationProvider(ABC):
    @abstractmethod
    def get_coordinates(self, city: str, country: str) -> dict:
        """Fetches latitude and longitude for a given city and country."""
        pass