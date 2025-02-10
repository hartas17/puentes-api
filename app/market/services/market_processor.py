from typing import Any, Dict
from app.topic.schemas.topic import TopicProcessor
from core.integrations.market.api_market import ApiMarketProvider

class MarketProcessor(TopicProcessor):
    async def process(self) -> Dict[str, Any]:
        """Processes market data based on the request filters."""

        provider = ApiMarketProvider()
        market_info = provider.get_market_data(self.filter_data.dict())

        return market_info