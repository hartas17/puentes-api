class SportDataParser:
    """Parses sport data from Sportradar API response."""

    @staticmethod
    def parse_leagues(data: dict) -> dict:
        """Extracts and formats league data."""
        return {
            "leagues": [
                {"id": league["id"], "name": league["name"], "category": league["category"]["name"]}
                for league in data.get("competitions", [])
            ]
        }

    @staticmethod
    def parse_seasons(data: dict) -> dict:
        """Extracts and formats season data."""
        return {
            "seasons": [
                {"id": season["id"], "year": season["year"]}
                for season in data.get("seasons", [])
            ]
        }

    @staticmethod
    def parse_teams(data: dict) -> dict:
        """Extracts and formats team data."""
        return {
            "teams": [
                {"id": team["id"], "name": team["name"]}
                for team in data.get("teams", [])
            ]
        }

    @staticmethod
    def parse_matches(data: dict) -> dict:
        """Extracts and formats match data."""
        return {
            "matches": [
                {
                    "id": match["id"],
                    "date": match["scheduled"],
                    "home_team": match["home"]["name"],
                    "away_team": match["away"]["name"],
                    "status": match["status"],
                }
                for match in data.get("matches", [])
            ]
        }
