from pydantic import BaseModel
from typing import Dict

class RuleSchema(BaseModel):
    topic: str  # "weather", "market", "sport", "flights"
    source: str  # API a consultar
    query_params: Dict[str, str]  # Parámetros para la API
    condition: Dict[str, str]
    active: bool

    class Config:
        schema_extra = {
            "example": {
                "topic": "weather",
                "source": "stormglass",
                "query_params": {"latitude": 40.7128,
                                 "longitude": -74.0060},
                "condition": {
                    "variable": "temperature",
                    "value": "25",
                    "operator": "gte"
                },
                "active": True,
            }
        }
