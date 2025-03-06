from pydantic import BaseModel, Field
from abc import ABC, abstractmethod
from uuid import UUID
from typing import Any, Dict
from .filter import FilterSchema
from ...flight.schemas.flight_filter import FlightFilterSchema
from ...sport.schemas.sport_filter import SportFilterSchema
from ...weather.schemas.weather import WeatherRequestSchema


class GetTopicInfoResponseSchema(BaseModel):
    id: UUID = Field(..., description="ID")
    type: str = Field(..., description="Type")
    description: str = Field(..., description="Description")

    class Config:
        orm_mode = True



class CreateTopicResponseSchema(BaseModel):
    type: str = Field(..., description="Type")
    description: str = Field(..., description="Description")

    class Config:
        orm_mode = True


class TopicProcessor(ABC):
    def __init__(self, filter_data: FilterSchema):
        self.filter_data = filter_data

    @abstractmethod
    def process(self) -> Dict[str, Any]:
        """Implement in child"""
        pass

class TopicWeatherProcessor(ABC):
    def __init__(self, filter_data: WeatherRequestSchema):
        self.filter_data = filter_data

    @staticmethod
    def evaluate(value: float, condition: str, threshold: float) -> bool:
        return eval(f"{value} {condition} {threshold}")

class TopicSportProcessor(ABC):
    def __init__(self, filter_data: SportFilterSchema):
        self.filter_data = filter_data

class TopicFlightProcessor(ABC):
    def __init__(self, filter_data: FlightFilterSchema):
        self.filter_data = filter_data