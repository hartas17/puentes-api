from typing import Optional, Dict
from pydantic import BaseModel, Field
from app.market.enums.market import MarketTypeEnum  # Enum for crypto, forex, market

class MarketFilterSchema(BaseModel):
    type: MarketTypeEnum = Field(..., description="Market type: 'crypto', 'forex', or 'stock'")
    user: str = Field(..., description="ID of the user requesting market data")
    base_currency: str = Field(..., description="Base currency (e.g., 'BTC', 'USD', 'AAPL')")
    quote_currency: Optional[str] = Field(None, description="Quote currency for forex or crypto (e.g., 'EUR', 'JPY')")
    interval: Optional[str] = Field(None, description="Time interval for market (e.g., '5min')")
    extra: Optional[Dict[str, str]] = Field(default=None, description="Additional parameters for filtering")

    class Config:
        schema_extra = {
            "example": {
                "type": "crypto",
                "user": "user@email.com",
                "base_currency": "BTC",
                "quote_currency": "EUR",
                "extra": {
                    "exchange": "binance"
                }
            }
        }