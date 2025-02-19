import requests
from datetime import datetime
from core.config import config
from .base_client import BaseSportProvider
from typing import Dict, List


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
        """   
        league_id = self.get_league_id_by_name(league) if league else None
        if league_id is not None:
            team_id = self.get_team_id(team, league_id)
        else:
            team_id = self.get_team_id(team)
            league_id = self.get_league_id_by_team_id(team_id)
        """

        params = {
            "team": 42,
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

    def get_league_id_by_name(self, name: str) -> int:
        """Gets a league ID by name."""
        params = {"name": name}
        data = self._make_request("leagues", params)
        return data[0]["league"]["id"]  # Extract first match


    def get_league_id_by_team_id(self, team: str) -> int:
        """Gets a league ID by name."""
        params = {"team": team}
        data = self._make_request("leagues", params)
        return data[0]["league"]["id"]  # Extract first match


    def get_last_match_score(self, sport: str, team: str, league: str = None) -> dict:
        """Extracts the last match score in a standardized JSON format."""

        if sport.lower() != "soccer":
            raise ValueError(f"Sport '{sport}' is not supported by API-Football.")
        """   
        league_id = self.get_league_id_by_name(league) if league else None
        if league_id is not None:
            team_id = self.get_team_id(team, league_id)
        else:
            team_id = self.get_team_id(team)
            league_id = self.get_league_id_by_team_id(team_id)
        """

        params = {
            "team": 42,
            "season": self.season
        }

        matches =  self._make_request("/fixtures", params)


        if not matches:
            return {"error": "No matches found"}

        # Sort matches by date (descending order)
        matches.sort(key=lambda x: datetime.strptime(x['fixture']['date'], '%Y-%m-%dT%H:%M:%S%z'), reverse=True)

        # Get the most recent match
        last_match = matches[0]

        return {
            "match_date": last_match['fixture']['date'],
            "league": {
                "id": last_match['league']['id'],
                "name": last_match['league']['name'],
                "country": last_match['league']['country'],
                "logo": last_match['league']['logo'],
                "flag": last_match['league']['flag']
            },
            "teams": {
                "home": {
                    "id": last_match['teams']['home']['id'],
                    "name": last_match['teams']['home']['name'],
                    "logo": last_match['teams']['home']['logo'],
                    "score": last_match['score']['fulltime']['home'],
                    "winner": last_match['teams']['home']['winner']
                },
                "away": {
                    "id": last_match['teams']['away']['id'],
                    "name": last_match['teams']['away']['name'],
                    "logo": last_match['teams']['away']['logo'],
                    "score": last_match['score']['fulltime']['away'],
                    "winner": last_match['teams']['away']['winner']
                }
            }
        }
