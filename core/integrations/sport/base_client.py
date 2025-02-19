from abc import ABC, abstractmethod
from typing import Dict


class BaseSportProvider(ABC):
    @abstractmethod
    def get_team_info(self, sport: str, team: str, season: str, league: str) -> dict:
        """Fetches information about a specific team."""
        pass

    @abstractmethod
    def get_league_id_by_name(self, name: str) -> dict:
        """Fetches information about a specific league by name."""
        pass

    @abstractmethod
    def get_league_id_by_team_id(self, name: str) -> dict:
        """Fetches information about a specific league by team."""
        pass

    @abstractmethod
    def get_last_match_score(self, sport: str, team: str, season: str = 2025, league: str = None) -> dict:
        """Fetches information about a specific league by team."""
        pass
