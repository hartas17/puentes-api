class FlightDataParser:
    """Parses flight tracking data from the AviationStack API response."""

    @staticmethod
    def parse_flight_status(data: dict) -> dict:
        """Extracts key flight tracking details like status, schedules, and terminals."""
        if "data" not in data or not data["data"]:
            return {"error": "No flight data found"}

        flight = data["data"][0]  # Get the most relevant flight

        return {
            "flight_number": flight["flight"]["number"],
            "flight_status": flight["flight_status"],
            "flight_date": flight["flight_date"],
            "airline": {
                "name": flight["airline"]["name"],
                "iata": flight["airline"]["iata"],
                "icao": flight["airline"]["icao"]
            },
            "departure": {
                "airport": flight["departure"]["airport"],
                "iata": flight["departure"]["iata"],
                "icao": flight["departure"]["icao"],
                "scheduled_time": flight["departure"]["scheduled"],
                "actual_time": flight["departure"].get("actual"),
                "terminal": flight["departure"].get("terminal"),
                "gate": flight["departure"].get("gate"),
                "delay_minutes": flight["departure"].get("delay")
            },
            "arrival": {
                "airport": flight["arrival"]["airport"],
                "iata": flight["arrival"]["iata"],
                "icao": flight["arrival"]["icao"],
                "scheduled_time": flight["arrival"]["scheduled"],
                "actual_time": flight["arrival"].get("actual"),
                "terminal": flight["arrival"].get("terminal"),
                "gate": flight["arrival"].get("gate"),
                "delay_minutes": flight["arrival"].get("delay")
            }
        }
