import logging
from abc import ABC, abstractmethod
from typing import Any, Dict
from pydantic import BaseModel

from app.flight.services.flight import FlightProcessor
from app.market.services.market_processor import MarketProcessor
from app.sport.services.sport import SportProcessor
from app.weather.services.weather import WeatherProcessor
from app.topic.enums.topics import TopicEnum
from app.topic.schemas import FilterSchema
from core.exceptions import TopicNotFoundException

class TopicProcessor(ABC):
    def __init__(self, filter_data: FilterSchema):
        self.filter_data = filter_data

    @abstractmethod
    async def process(self) -> Dict[str, Any]:
        """Implement in child"""
        pass


class TopicProcessorFactory:
    processors = {
        TopicEnum.SPORTS.value: SportProcessor,
        TopicEnum.WEATHER.value: WeatherProcessor,
        TopicEnum.MARKET.value: MarketProcessor,
        TopicEnum.FLIGHTS.value: FlightProcessor,
    }

    @classmethod
    async def get_processor(cls, filter_data: BaseModel, type: str) -> TopicProcessor:
        processor_class = cls.processors.get(type)
        if not processor_class:
            raise TopicNotFoundException
        return processor_class(filter_data)