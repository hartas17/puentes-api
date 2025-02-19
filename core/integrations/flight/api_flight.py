import requests

from app.flight.schemas.flight_filter import FlightFilterSchema
from core.config import config
from typing import Optional

from core.exceptions.flight import FlightAPIError, FlightNotFoundException
from core.integrations.flight.base_flight_provider import BaseFlightProvider
from core.integrations.flight.flight_parser import FlightDataParser

class ApiFlightProvider(BaseFlightProvider):
    def __init__(self):
        self.base_url = config.API_FLIGHT_BASE_URL
        self.api_key = config.API_FLIGHT_API_KEY
        self.session = requests.Session()

    def _make_request(self, endpoint: str, params: dict) -> dict:
        """Helper method to perform API requests with error handling."""
        params["access_key"] = self.api_key  # Add API key
        url = f"{self.base_url}/{endpoint}"

        response = self.session.get(url, params=params)

        if response.status_code == 404:
            raise FlightNotFoundException()
        elif response.status_code >= 400:
            raise FlightAPIError(f"Flight API error: {response.text}")

        try:
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise FlightAPIError(f"Unexpected error: {e}")

    def get_flight_status(self, filter_data: FlightFilterSchema) -> dict:
        """Fetches the latest flight status from AviationStack based on filter_data."""

        # Convert schema to dictionary and filter out None values
        params = {key: value for key, value in filter_data.dict(exclude_none=True).items()}

        # Rename keys to match API requirements
        param_mappings = {
            "flight_number": "flight_number",
            "flight_date": "flight_date",
            "airline_name": "airline_name",
            "airline_iata": "airline_iata",
            "airline_icao": "airline_icao",
            "flight_status": "flight_status",
            "dep_iata": "dep_iata",
            "arr_iata": "arr_iata",
            "dep_icao": "dep_icao",
            "arr_icao": "arr_icao",
            "arr_scheduled_time_dep": "arr_scheduled_time_dep",
            "arr_scheduled_time_arr": "arr_scheduled_time_arr"
        }

        # Transform params to match API expected names
        params = {param_mappings[key]: value for key, value in params.items() if key in param_mappings}

        # Call API with the filtered params
        data = self._make_request("/v1/flights",params)
        return FlightDataParser.parse_flight_status(data)

