import logging
from typing import Any, Dict

from app.flight.schemas.flight_filter import FlightFilterSchema
from app.topic.schemas.topic import TopicFlightProcessor
from core.integrations.flight.api_flight import ApiFlightProvider


logging.basicConfig(
    level=logging.DEBUG,  # Nivel de log (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger("FlightProcessor")

class FlightProcessor(TopicFlightProcessor):
    async def process(self) -> Dict[str, Any]:
        """Processes flight data based on the request filters."""

        provider = ApiFlightProvider()
        flight_info = provider.get_flight_status(self.filter_data)

        return flight_info

    @staticmethod
    def validate_data(params: dict):
        """Ensures the request contains valid parameters."""
        required_fields = ["dep_iata", "arr_iata"]
        missing = [field for field in required_fields if field not in params]

        if missing:
            raise ValueError(f"Missing required fields: {', '.join(missing)}")

    @staticmethod
    def get_data(params: dict) -> dict:
        """Fetches real-time flight status."""
        provider = ApiFlightProvider()
        flight_schema = FlightFilterSchema(**params)
        logger.info(f"🔹 Valor enviado para flight: {flight_schema}")

        flight_data = provider.get_flight_status(flight_schema)
        logger.info(f"🔹 Valor obtenido para flight: {flight_data}")

        return flight_data.get("flight_status")