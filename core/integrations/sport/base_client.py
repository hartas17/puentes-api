import requests

from abc import ABC, abstractmethod


class BaseSportProvider(ABC):
    @abstractmethod
    def get_team_info(self, sport: str, team: str, league: str) -> dict:
        """Fetches information about a specific team."""
        pass

    @abstractmethod
    def get_league_id(self, name: str) -> dict:
        """Fetches information about a specific league."""
        pass
