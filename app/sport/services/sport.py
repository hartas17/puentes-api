import logging
from typing import Any, Dict
from app.topic.schemas.topic import TopicProcessor
from core.integrations.sport.api_soccer import SoccerAPIClient
from core.integrations.sport.api_sport import ApiSportProvider
from app.sport.enum.sport import SportEnum

logger = logging.getLogger(__name__)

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

    @staticmethod
    def validate_data(self, params: Dict[str, Any]) -> None:
        """Validates that the required parameters are present and valid."""

        required_fields = ["team", "season"]

        # Ensure required fields exist
        for field in required_fields:
            if field not in params:
                raise ValueError(f"Missing required parameter: {field}")

        # Validate season is a valid year
        if not isinstance(params["season"], str) or not params["season"].isdigit():
            raise ValueError("Invalid season format. It should be a string representing a year (e.g., '2024').")

        # Ensure team name is provided
        if not isinstance(params["team"], str) or not params["team"].strip():
            raise ValueError("Invalid team name. It must be a non-empty string.")

        # Validate optional league field
        if "league" in params and not isinstance(params["league"], str):
            raise ValueError("Invalid league format. It must be a string.")

        logger.info(f"✅ Validation passed for parameters: {params}")

    @staticmethod
    def get_data(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Fetches the latest match score based on request parameters."""

        self.validate_data(params)  # Ensure the request data is valid

        sport = params.get(".type", "").lower()
        team = params["team"]
        season = params["season"]
        league = params.get("league")

        if sport == SportEnum.soccer.value:
            client = SoccerAPIClient(provider_name="api-football")
        elif sport in [SportEnum.basketball.value, SportEnum.f1.value, SportEnum.baseball.value]:
            client = ApiSportProvider(provider_name="sportradar", sport=sport)
        else:
            raise ValueError(f"Sport '{sport}' is not supported.")

        logger.info(f"🔹 Fetching last match score for: {sport} | Team: {team} | Season: {season} | League: {league}")

        match_data = client.get_last_match_score(sport, team, season, league)

        if not match_data:
            raise ValueError(f"No match data found for {team} in {season} season.")

        return match_data