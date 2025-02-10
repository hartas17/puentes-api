import logging


class StormGlassWeatherParser:
    """Parses weather data from the StormGlass API response."""

    @staticmethod
    def parse(data: dict) -> dict:
        """Extracts temperature data from StormGlass response and standardizes it."""
        temperature_data = [
            {"time": entry["time"], "value": entry["airTemperature"]["noaa"]}
            for entry in data.get("hours", [])
            if "airTemperature" in entry and "noaa" in entry["airTemperature"]
        ]

        return {
            "latitude": data["meta"]["lat"],
            "longitude": data["meta"]["lng"],
            "temperature": temperature_data
        }