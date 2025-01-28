from core.integrations.sport.api_football import ApiFootballProvider
from core.integrations.sport.base_client import BaseSportProvider

class SportAPIClient:
    def __init__(self, provider_name: str):
        self.provider_name = provider_name
        self.provider = self._get_provider()

    def _get_provider(self) -> BaseSportProvider:
        """Returns an instance of the provider based on the provider name."""
        if self.provider_name == "api-football":
            return ApiFootballProvider()
        raise ValueError(f"Proveedor '{self.provider_name}' not supported.")

    def get_team_info(self, sport: str, team: str,  league: str) -> dict:
        """Delegates the team info retrieval to the selected provider."""
        return self.provider.get_team_info(sport, team, league)

    def get_league_id(self, name: str) -> dict:
        return self.provider.get_league_id(name)