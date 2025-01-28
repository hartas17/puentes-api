from app.topic.schemas.topic import TopicProcessor
from typing import Any, Dict

class WeatherProcessor(TopicProcessor):
    async def process(self) -> Dict[str, Any]:
        return {
            "message": "Processing Weather data",
            "keywords": self.filter_data.keywords,
            "date": self.filter_data.date,
        }