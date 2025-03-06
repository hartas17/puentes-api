# Puentes Topics API


## Run

## Requirements

- [Python 3.10.5](https://www.python.org/downloads/release/python-3105/)
- [Python Venv](https://docs.python.org/3/library/venv.html)
- [Docker (for containerization)](https://www.docker.com/)


## Installation

### Clone the repository

```bash
git clone https://github.com/a1500llc/puentes-helpers-api
cd puentes-helpers-api
```

## Manual config

### Create and activate a virtual environment (optional)
```bash
python -m venv venv
source venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Config env
```bash
cp env_default .env
```

```
# .env
WRITER_DB_URL=postgres://user:password@localhost/dbname # Specify your db config
READER_DB_URL=postgres://user:password@localhost/dbname # Specify your db config
SECRET_KEY=mysecretkey
DEBUG=True

API_WEATHER_BASE_URL = "https://api.stormglass.io/v2/weather/point"
API_WEATHER_API_KEY = API-KEY from stormglass
API_GEO_BASE_URL = "https://api.geoapify.com/v1/geocode/search"
API_GEO_API_KEY = API_KEY from geoapify
API_MARKET_BASE_URL = "https://www.alphavantage.co/query"
API_MARKET_API_KEY = API-KEY from alphavantage
API_SPORT_BASE_URL = "https://api.sportradar.com"
API_SPORT_API_KEY = API-KEY from api.sportradar
API_FLIGHT_BASE_URL = "https://api.aviationstack.com"
API_FLIGHT_API_KEY = API-KEY from aviationstack
API_FOOTBALL_BASE_URL = "https://v3.football.api-sports.io"
API_FOOTBALL_API_KEY = API-KEY from football.api
```

### Run migrations
```bash
alembic upgrade head
```

### Run with Uvicorn (without Docker)
```python
uvicorn app.server:app --host 0.0.0.0 --port 8000 --reload
```

## Docker Config
```bash
docker-compose --env-file .env  up --build
```

## Start Redis(Required)
```bash
redis-server
sudo systemctl start redis
```

# Run Celery Worker and Beat Debug
```bash
celery -A celery_task.worker worker --loglevel=info
celery -A celery_task.celery_app.celery_app beat --loglevel=info
```

# Run Celery Worker and Beat Debug
```bash
celery -A celery_task.worker worker --loglevel=debug
celery -A celery_task.celery_app.celery_app beat --loglevel=debug
```

## AsyncTask With Docker
```bash
docker logs -f celery_worker
docker logs -f celery_beat
docker-compose up -d
```

## API Documentation
The API provides multiple endpoints to retrieve information on different topics, including sports, weather, and market data (crypto, forex, stocks).

To access the documentation, visit:
```bash
{{base_project_url}}/docs
````
Example
```bash
http://127.0.0.1:8000/docs
```


## Weather API Request
The `/query/weather` endpoint allows users to fetch current and forecasted weather information.

### API provider
[stormglass](https://stormglass.io/) - Weather API

[geoapify](https://www.geoapify.com/) - City to Geo API

### Endpoint
``` http
POST /query/weather
```

#### **📌 Request Body Parameters**
| Parameter             | Type      | Required | Description |
|----------------------|----------|-----------|-------------|
| `type`             | `string`  | ✅ | Must be `"weather"` |
| `user`             | `string`  | ✅ | User ID requesting weather data |
| `location.city`    | `string`  | ❌ | City name for weather lookup (required if no latitude/longitude) |
| `location.country` | `string`  | ❌ | Country code (ISO 3166-1 alpha-2) (required if using city) |
| `location.latitude`  | `float`   | ❌ | Latitude coordinate (required if no city/country) |
| `location.longitude` | `float`   | ❌ | Longitude coordinate (required if using latitude) |
| `options.forecast`   | `boolean` | ❌ | Whether to include forecast data |
| `options.current`    | `boolean` | ❌ | Whether to include current weather data |
| `options.hourly`     | `boolean` | ❌ | Whether to include hourly weather data |
| `options.alerts`     | `boolean` | ❌ | Whether to include weather alerts |

### Example Requests
#### Request with City & Country
```json
{
    "type": "weather",
    "user": "user@email.com",
    "location": {
        "city": "Madrid",
        "country": "ES"
    },
    "options": {
        "forecast": true,
        "current": true,
        "hourly": false,
        "alerts": true
    }
}
```
#### Request with Latitude & Longitude
```json
{
    "type": "weather",
    "user": "user@email.com",
    "location": {
        "latitude": 40.7128,
        "longitude": -74.0060
    },
    "options": {
        "forecast": true,
        "current": true,
        "hourly": false,
        "alerts": false
    }
}
```
### Example respose
```json
{
    "latitude": 40.7128,
    "longitude": -74.0060,
    "temperature": [
        {
            "time": "2025-02-07T00:00:00+00:00",
            "value": 27.2
        },
        {
            "time": "2025-02-16T23:00:00+00:00",
            "value": 27.35
        },
        {
            "time": "2025-02-17T00:00:00+00:00",
            "value": 28.02
        }
    ]
}
```


## Market API Request
The `/query/market` endpoint allows users to fetch crypto, forex, and stock data from AlphaVantage.

### API provider
[alphavantage](https://www.alphavantage.co/documentation/) - Market API

### endpoint
```http
POST /query/market
```

#### **📌 Request Body Parameters**
| Parameter       | Type    | Required | Description |
|---------------|--------|-----------|-------------|
| `type`       | `string` | ✅ | Market type: `"crypto"`, `"forex"`, or `"stock"` |
| `user`       | `string` | ✅ | User ID requesting market data |
| `base_currency` | `string` | ✅ | Symbol for the base currency (e.g., `"BTC"`, `"USD"`, `"AAPL"`) |
| `quote_currency` | `string` | ❌ | Required for **crypto** and **forex**, ignored for **stocks** |
| `interval`   | `string` | ❌ | Time interval for **stocks** (e.g., `"5min"`) |
| `extra`      | `dict`   | ❌ | Additional parameters |

### Example Requests
#### Crypto Request
```json
{
    "type": "crypto",
    "user": "user@email.com",
    "base_currency": "BTC",
    "quote_currency": "EUR",
    "extra": {
        "exchange": "binance"
    }
}
```
#### Forex
```json
{
    "type": "forex",
    "user": "user@email.com",
    "base_currency": "USD",
    "quote_currency": "JPY"
}
```

#### Stock
```json
{
    "type": "stock",
    "user": "user@email.com",
    "base_currency": "IBM",
    "interval": "5min"
}
```
###  Example Responses
#### Crypto
```json
{
    "type": "crypto",
    "base_currency": "BTC",
    "quote_currency": "EUR",
    "symbol": null,
    "last_updated": "2025-02-10 03:56:09",
    "exchange_rate": 93802.52,
    "price": null,
    "historical_prices": null
}
```
#### Forex
```json
{
    "type": "forex",
    "base_currency": "USD",
    "quote_currency": "JPY",
    "symbol": null,
    "last_updated": "2025-02-10 04:00:01",
    "exchange_rate": 151.918,
    "price": null,
    "historical_prices": null
}
```
#### stock
```json
{
    "type": "stock",
    "base_currency": null,
    "quote_currency": null,
    "symbol": "IBM",
    "last_updated": "2025-02-07 19:55:00",
    "exchange_rate": null,
    "price": 252.00,
    "historical_prices": [
        {
            "time": "2025-02-07 19:55:00",
            "open": 252.00,
            "high": 252.00,
            "low": 252.00,
            "close": 252.00,
            "volume": 1
        },
        {
            "time": "2025-02-07 19:50:00",
            "open": 252.01,
            "high": 252.10,
            "low": 252.00,
            "close": 252.10,
            "volume": 354
        }
    ]
}
```

## Sports API Request
The `/query/sport` endpoint allows users to fetch the latest match results for a specific team.

### API provider
[api-football](https://www.api-football.com/) - Sport API


### Endpoint
```http
POST /query/sport
```


### **📌 Request Body Parameters**
| Parameter        | Type    | Required | Description                                                   |
|------------------|--------|-----------|---------------------------------------------------------------|
| `type`           | `string` | ✅ | Sports type: `"soccer"`, `"baseball"`, or `"basketball"`      |
| `user`           | `string` | ✅ | User ID requesting market data                                |
| `season`           | `string` | ✅ | Specific date for filtering (not currently used)              |
| `quote_currency` | `string` | ❌ | Required for **crypto** and **forex**, ignored for **stocks** |
| `extra`          | `dict`   | ❌ | Additional parameters                                         |

### Example Requests
```json
{
    "type": "soccer",
    "user": "user@email.com",
    "season": "2023",
    "extra": {
        "team": "arsenal"
    }
}
```

### Example Response
```json
{
    "match_date": "2024-05-19T15:00:00+00:00",
    "league": {
        "id": 39,
        "name": "Premier League",
        "country": "England",
        "logo": "https://media.api-sports.io/football/leagues/39.png",
        "flag": "https://media.api-sports.io/flags/gb-eng.svg"
    },
    "teams": {
        "home": {
            "id": 42,
            "name": "Arsenal",
            "logo": "https://media.api-sports.io/football/teams/42.png",
            "score": 2,
            "winner": true
        },
        "away": {
            "id": 45,
            "name": "Everton",
            "logo": "https://media.api-sports.io/football/teams/45.png",
            "score": 1,
            "winner": false
        }
    }
}
```

## Flight API Request
The `/query/flight` endpoint allows users to track flights in real-time, including **status updates, departure/arrival times, terminals, and gates**.

### API provider
[aviationstack](https://aviationstack.com/documentation) - Flight API

### Endpoint
```http
POST /query/flight
```


### **📌 Request Body Parameters**
| Parameter               | Type     | Required | Description                                                                        |
|-------------------------|---------|----------|------------------------------------------------------------------------------------|
| `type`                 | `string` | ✅ | Must be `"flight"`                                                                 |
| `user`                 | `string` | ✅ | User ID requesting flight information                                              |
| `flight_number`        | `string` | ❌ | Flight number (e.g., `"AA100"`)                                                    |
| `flight_date`          | `string` | ❌ | Flight date in `YYYY-MM-DD` format                                                 |
| `airline_name`         | `string` | ❌ | Full airline name (e.g., `"American Airlines"`)                                    |
| `airline_iata`         | `string` | ❌ | Airline IATA code (e.g., `"AA"`)                                                   |
| `airline_icao`         | `string` | ❌ | Airline ICAO code (e.g., `"AAL"`)                                                  |
| `flight_status`        | `string` | ❌ | Flight status (`"scheduled"`, `"active"`, `"landed"`, `"cancelled"`,`"incident"`,`"diverted"`) |
| `dep_iata`            | `string` | ❌ | Departure airport IATA code (e.g., `"JFK"`)                                        |
| `arr_iata`            | `string` | ❌ | Arrival airport IATA code (e.g., `"LAX"`)                                          |
| `dep_icao`            | `string` | ❌ | Departure airport ICAO code (e.g., `"KJFK"`)                                       |
| `arr_icao`            | `string` | ❌ | Arrival airport ICAO code (e.g., `"KLAX"`)                                         |
| `arr_scheduled_time_dep` | `string` | ❌ | Scheduled departure date (`YYYY-MM-DD`)                                            |
| `arr_scheduled_time_arr` | `string` | ❌ | Scheduled arrival date (`YYYY-MM-DD`)                                              |

### Example Requests
```json
{
  "type": "flight",
  "user": "user@email.com",
  "dep_iata": "JFK",
  "arr_iata": "LAX"
}
```

### Example Response
```json
{
  "flight_number": "1",
  "flight_status": "landed",
  "flight_date": "2025-02-18",
  "airline": {
    "name": "American Airlines",
    "iata": "AA",
    "icao": "AAL"
  },
  "departure": {
    "airport": "John F Kennedy International",
    "iata": "JFK",
    "icao": "KJFK",
    "scheduled_time": "2025-02-18T06:59:00+00:00",
    "actual_time": "2025-02-18T07:29:00+00:00",
    "terminal": "8",
    "gate": "3",
    "delay_minutes": 30
  },
  "arrival": {
    "airport": "Los Angeles International",
    "iata": "LAX",
    "icao": "KLAX",
    "scheduled_time": "2025-02-18T10:28:00+00:00",
    "actual_time": "2025-02-18T10:29:00+00:00",
    "terminal": "4",
    "gate": "48B",
    "delay_minutes": 1
  }
}
```

## AsynctTask
The `/topic/rules` endpoint allows users to schedule asynct task aler.


### Endpoint
```http
POST /topic/rules
```


### 📌 Request Body Parameters

| **Parameter**    | **Type**    | **Required** | **Description** |
|-----------------|------------|------------|----------------|
| `topic`        | `string`    | ✅ | Defines the topic of the rule: `"weather"`, `"market"`, `"sport"`, `"flights"` |
| `source`       | `string`    | ❌  | API from which the data will be retrieved (e.g., `"stormglass"`, `"alphavantage"`) |
| `query_params` | `object`    | ✅ | Specific parameters for the API (e.g., latitude/longitude for `weather`) |
| `condition`    | `object`    | ✅ | Condition to evaluate, using `{ "variable": X, "value": Y, "operator": Z }` format |
| `active`       | `boolean`   | ✅ | Indicates if the rule is enabled (`true`) or disabled (`false`) |

---

### 📌 Available Operators in `condition`

| **Operator** | **Symbol** | **Example** |
|-------------|-----------|------------|
| `eq` (equal) | `==` | `"temperature": 25, "operator": "eq"` → ✅ **Valid if temperature is exactly 25°C** |
| `neq` (not equal) | `!=` | `"exchange_rate": 60000, "operator": "neq"` → ✅ **Valid if BTC/USD is different from 60,000** |
| `gt` (greater than) | `>` | `"temperature": 30, "operator": "gt"` → ✅ **Valid if temperature is greater than 30°C** |
| `gte` (greater than or equal) | `>=` | `"price": 250, "operator": "gte"` → ✅ **Valid if price is 250 or higher** |
| `lt` (less than) | `<` | `"temperature": 10, "operator": "lt"` → ✅ **Valid if temperature is less than 10°C** |
| `lte` (less than or equal) | `<=` | `"exchange_rate": 1.2, "operator": "lte"` → ✅ **Valid if exchange rate is 1.2 or lower** |



### Example Requests
#### Market
```json
{
  "topic": "market",
  "source": "null",
  "query_params": {
    "type": "crypto",
    "user": "user@email.com",
    "base_currency": "BTC",
    "quote_currency": "EUR"
  },
  "condition": {
    "variable": "price",
    "value": "25",
    "operator": "gte"
  },
  "active": true
}
```
#### Wather
```json
{
  "topic": "weather",
  "source": "stormglass",
  "query_params": {
    "latitude": 40.7128,
    "longitude": -74.006
  },
  "condition": {
    "variable": "temperature",
    "value": "25",
    "operator": "gte"
  },
  "active": true
}
```
#### Flight
```json
{
  "topic": "flights",
  "source": "aviationstack",
  "query_params": {
    "type": "flight",
    "user": "user@email.com",
    "dep_iata": "JFK",
    "arr_iata": "LAX"
  },
  "condition": {
    "variable": "flight_status",
    "value": "landed",
    "operator": "eq"
  },
  "active": true
}
```


## Base Project Structure
```bash
puentes_api/ 
  api/                      #Endpoint definitions for each topic or resource
    topic/
    __init__.py
  app/                      #Business logic, including models, schemas, services, and enums
    crypto/
    flight/
    sport/
    market/
    topic/
    weather/
    __init__.py
    server.py
  celery_task/              #Logic for asynchronous tasks using Celery.
    tasks/
    __init__.py
  core/                     #Shared components and utilities that are central to the application's functionality.
  integrations/             #Handles the integration with third-party APIs. This directory is divided into subdirectories by topic
    sport/
      __init__.py  
      base_client.py        # Abstract base class defining the interface for sport-related API providers.
      api_football.py       # Implementation of a client for the api-football.com API.
    sport_api_client.py     # Centralized client class for dynamically selecting and interacting with sport API providers.
    db/
    exceptions/
    fastapi/
    helpers/
    repository/
    utils/
    __init__.py
    config.py
  docker/
  migrations/
  tests/
  .env
  .gitignore
  alembic.ini
```