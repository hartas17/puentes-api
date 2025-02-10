from typing import Optional, List, Dict
from pydantic import BaseModel, Field

from app.sport.enum.sport import SportEnum


class FilterSchema(BaseModel):
    type: str = Field(default=None, description="Type for filtering the data")
    user: str = Field(None, description="ID of the user requesting the topic information")
    date: Optional[str] = Field(default=None, description="Date or range for filtering the data")
    keywords: Optional[List[SportEnum]] = Field(default=None, description="List of keywords for filtering")
    location: Optional[str] = Field(default=None, description="Location filter for topics like weather or flights")
    extra: Optional[Dict[str, str]] = Field(
        default=None,
        description="Extra parameters for filtering, specific to the type of topic",
    )

    class Config:
        schema_extra = {
            "example": {
                "type": "sport",
                "user": "user@email.com",
                "date": "01-01-2025",
                "keywords": ["soccer"],
                "location": "stadium",
                "extra": {
                    "team": "arsenal",
                    "league": "premier league",
                    "info": "last game"
                }
            }
        }

