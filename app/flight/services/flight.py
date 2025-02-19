from typing import Any, Dict
from app.topic.schemas.topic import TopicFlightProcessor
from core.integrations.flight.api_flight import ApiFlightProvider

class FlightProcessor(TopicFlightProcessor):
    async def process(self) -> Dict[str, Any]:
        """Processes flight data based on the request filters."""

        provider = ApiFlightProvider()
        flight_info = provider.get_flight_status(self.filter_data)

        return flight_info
