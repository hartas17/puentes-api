from typing import Optional, Dict
from pydantic import BaseModel, Field, root_validator

from core.exceptions.weather import WeatherInvalidLocationException


class LocationSchema(BaseModel):
    city: Optional[str] = Field(None, description="City name for location-based weather queries")
    country: Optional[str] = Field(None, description="Country code (ISO 3166-1 alpha-2) for location-based queries")
    latitude: Optional[float] = Field(None, description="Latitude coordinate for direct location queries")
    longitude: Optional[float] = Field(None, description="Longitude coordinate for direct location queries")

    @root_validator
    def check_location(cls, values):
        city, country, latitude, longitude = values.get("city"), values.get("country"), values.get("latitude"), values.get("longitude")
        if (latitude is None or longitude is None) and (city is None or country is None):
            raise WeatherInvalidLocationException()
        return values

class WeatherOptionsSchema(BaseModel):
    forecast: bool = Field(False, description="Whether to include forecast data")
    current: bool = Field(True, description="Whether to include current weather data")
    hourly: bool = Field(False, description="Whether to include hourly weather data")
    alerts: bool = Field(False, description="Whether to include weather alerts")


class WeatherRequestSchema(BaseModel):
    location: LocationSchema
    options: WeatherOptionsSchema

    class Config:
        schema_extra = {
            "example": {
                "location": {
                    "city": "Madrid",
                    "country": "ES"
                },
                "options": {
                    "forecast": True,
                    "current": True,
                    "hourly": False,
                    "alerts": True
                }
            }
        }
