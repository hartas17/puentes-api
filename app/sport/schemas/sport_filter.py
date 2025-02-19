from typing import Optional, Dict
from pydantic import BaseModel, Field
from app.sport.enum.sport import SportEnum  # Enum "soccer", "mlb", etc.

class SportFilterSchema(BaseModel):
    type: SportEnum = Field(..., description="Sport type: 'soccer' or 'mlb'")
    user: str = Field(..., description="User ID requesting sport data")
    extra: Optional[Dict[str, str]] = Field(default=None, description="Additional filtering parameters")

    class Config:
        schema_extra = {
            "example": {
                "type": "soccer",
                "user": "user@email.com",
                "extra": {
                    "team": "arsenal",
                    "league": "premier league",
                    "season": "2025"
                }
            }
        }
