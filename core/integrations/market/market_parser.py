class MarketDataParser:
    """Parses market data from AlphaVantage API response."""

    @staticmethod
    def parse(market_type: str, data: dict) -> dict:
        """Extracts relevant data and standardizes the response format."""

        if market_type in ["crypto", "forex"]:
            return MarketDataParser._parse_currency_exchange(market_type, data)
        elif market_type == "stock":
            return MarketDataParser._parse_stock_data(data)
        return {}

    @staticmethod
    def _parse_currency_exchange(market_type: str, data: dict) -> dict:
        """Parses crypto and forex exchange rate response."""

        key = "Realtime Currency Exchange Rate"
        if key not in data:
            return {}

        exchange_data = data[key]
        return {
            "type": market_type,
            "base_currency": exchange_data["1. From_Currency Code"],
            "quote_currency": exchange_data["3. To_Currency Code"],
            "symbol": None,
            "last_updated": exchange_data["6. Last Refreshed"],
            "exchange_rate": float(exchange_data["5. Exchange Rate"]),
            "price": None,
            "historical_prices": None
        }

    @staticmethod
    def _parse_stock_data(data: dict) -> dict:
        """Parses stock price response and extracts the latest available price."""

        time_series_key = next((k for k in data.keys() if "Time Series" in k), None)
        if not time_series_key:
            return {}

        latest_timestamp = max(data[time_series_key].keys())
        latest_data = data[time_series_key][latest_timestamp]

        historical_prices = [
            {
                "time": timestamp,
                "open": float(entry["1. open"]),
                "high": float(entry["2. high"]),
                "low": float(entry["3. low"]),
                "close": float(entry["4. close"]),
                "volume": int(entry["5. volume"])
            }
            for timestamp, entry in data[time_series_key].items()
        ]

        return {
            "type": "stock",
            "base_currency": None,
            "quote_currency": None,
            "symbol": data["Meta Data"]["2. Symbol"],
            "last_updated": latest_timestamp,
            "exchange_rate": None,
            "price": float(latest_data["1. open"]),
            "historical_prices": historical_prices
        }
