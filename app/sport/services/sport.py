from typing import Any, Dict

from app.topic.schemas.topic import TopicProcessor
from core.integrations.sport_api import SportAPIClient


class SportProcessor(TopicProcessor):

    async def process(self) -> Dict[str, Any]:
        sport = self.filter_data.keywords[0]
        team = self.filter_data.extra.get('team')
        league = self.filter_data.extra.get('league', None)
        client = SportAPIClient(provider_name="api-football")
        team_info = client.get_team_info(sport, team, league)
        return team_info