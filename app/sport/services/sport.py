from typing import Any, Dict
from app.topic.schemas.topic import TopicProcessor
from core.integrations.sport.api_soccer import SoccerAPIClient
from core.integrations.sport.api_sport import ApiSportProvider
from app.sport.enum.sport import SportEnum

class SportProcessor(TopicProcessor):
    async def process(self) -> Dict[str, Any]:
        """Processes sport data based on the request filters."""

        sport = self.filter_data.type # Get sport type (e.g., "soccer", "nba", "mlb")
        team = self.filter_data.extra.get('team')
        league = self.filter_data.extra.get('league', None)
        season = self.filter_data.extra.get('season', None)

        if sport == SportEnum.soccer.value:
            client = SoccerAPIClient(provider_name="api-football")
        elif sport in [SportEnum.basketball.value, SportEnum.f1.value, SportEnum.baseball.value]:
            client = ApiSportProvider(provider_name="sportradar", sport=sport)
        else:
            raise ValueError(f"Sport '{sport}' is not supported.")

        team_info = client.get_last_match_score(sport, team, season, league)
        return team_info