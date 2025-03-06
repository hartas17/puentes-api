import logging
from typing import Any, Dict

from app.market.schemas.market import MarketFilterSchema
from app.topic.schemas.topic import TopicProcessor
from core.exceptions.market import MarketBadRequestException
from core.integrations.market.api_market import ApiMarketProvider

logging.basicConfig(
    level=logging.DEBUG,  # Nivel de log (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger("MarketProcessor")

class MarketProcessor(TopicProcessor):
    async def process(self) -> Dict[str, Any]:
        """Processes market data based on the request filters."""

        provider = ApiMarketProvider()
        market_info = provider.get_market_data(self.filter_data.dict())

        return market_info

    @staticmethod
    def validate_data(params: Dict[str, Any]) -> None:
        """Validates required parameters for different market types."""
        required_fields = ["type", "user", "base_currency"]

        if params["type"] in ["crypto", "forex"] and not params.get("quote_currency"):
            raise MarketBadRequestException("quote_currency is required for crypto and forex.")

        if params["type"] == "stock" and not params.get("interval"):
            raise MarketBadRequestException("interval is required for stock data.")

        for field in required_fields:
            if field not in params or not params[field]:
                raise MarketBadRequestException(f"Missing required field: {field}")

    @staticmethod
    def get_data(params: Dict[str, Any]) -> float:
        """Fetches the latest market data based on request parameters."""
        MarketProcessor.validate_data(params)  # Ensure the request data is valid

        provider = ApiMarketProvider()
        location_schema = MarketFilterSchema(**params)
        logger.info(f"🔹 Valor enviado para market: {location_schema}")

        market_data = provider.get_market_data(location_schema.dict())

        logger.info(f"🔹 Valor obtenido para market: {market_data}")

        return market_data.get("price") or market_data.get("exchange_rate")