import logging

import requests
from core.config import config
from .base_client import BaseSportProvider


class ApiFootballProvider(BaseSportProvider):
    def __init__(self):
        self.base_url = config.API_FOOTBALL_BASE_URL
        self.api_key = config.API_FOOTBALL_API_KEY
        self.season = 2023
        self.session = requests.Session()  # Optimiza la reutilización de conexiones

    def headers(self) -> dict:
        return {
            "x-rapidapi-host": self.base_url,
            "x-rapidapi-key": self.api_key
        }

    def _make_request(self, endpoint: str, params: dict) -> dict:
        """Helper method to make API requests with error handling."""
        url = f"{self.base_url}/{endpoint}"
        response = self.session.get(url, params=params, headers=self.headers())

        try:
            response.raise_for_status()
            data = response.json()
            if "response" in data and data["response"]:
                return data["response"]
            else:
                raise ValueError(f"No results found for {params}")
        except requests.RequestException as e:
            raise RuntimeError(f"API request failed: {e}")

    def get_team_info(self, sport: str, team: str, league: str = None) -> dict:
        """Fetches team statistics for a given sport and team."""
        if sport.lower() != "soccer":
            raise ValueError(f"Sport '{sport}' is not supported by API-Football.")

        league_id = self.get_league_id(league) if league else None
        team_id = self.get_team_id(team, league_id)

        params = {
            "league": league_id,
            "team": team_id,
            "season": self.season
        }

        return self._make_request("teams/statistics", params)

    def get_team_id(self, name: str, league_id: str = None) -> int:
        """Gets a team ID by name and optionally league ID."""
        params = {"search": name}
        if league_id:
            params = {"league": league_id, "season": self.season, "name": name}

        data = self._make_request("teams", params)
        return data[0]["team"]["id"]  # Extract first match

    def get_league_id(self, name: str) -> int:
        """Gets a league ID by name."""
        params = {"name": name}
        data = self._make_request("leagues", params)
        return data[0]["league"]["id"]  # Extract first match