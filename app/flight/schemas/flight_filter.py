from typing import Optional
from pydantic import BaseModel, Field

class FlightFilterSchema(BaseModel):
    type: str = Field(..., description="Must be 'flight'")
    user: str = Field(..., description="User ID requesting flight information")
    flight_number: Optional[str] = Field(None, description="Flight number (e.g., 'AA100')")
    flight_date: Optional[str] = Field(None, description="Date of the flight (YYYY-MM-DD)")
    airline_name: Optional[str] = Field(None, description="Full airline name (e.g., 'American Airlines')")
    airline_iata: Optional[str] = Field(None, description="IATA airline code (e.g., 'AA')")
    airline_icao: Optional[str] = Field(None, description="ICAO airline code (e.g., 'AAL')")
    flight_status: Optional[str] = Field(None, description="Current flight status (e.g., 'scheduled', 'active', 'landed')")
    dep_iata: Optional[str] = Field(None, description="Departure airport IATA code (e.g., 'JFK')")
    arr_iata: Optional[str] = Field(None, description="Arrival airport IATA code (e.g., 'LAX')")
    dep_icao: Optional[str] = Field(None, description="Departure airport ICAO code (e.g., 'KJFK')")
    arr_icao: Optional[str] = Field(None, description="Arrival airport ICAO code (e.g., 'KLAX')")
    arr_scheduled_time_dep: Optional[str] = Field(None, description="Scheduled departure date (YYYY-MM-DD)")
    arr_scheduled_time_arr: Optional[str] = Field(None, description="Scheduled arrival date (YYYY-MM-DD)")

    class Config:
        schema_extra = {
            "example": {
                "type": "flight",
                "user": "user@email.com",
                "dep_iata": "JFK",
                "arr_iata": "LAX"
            }
        }
