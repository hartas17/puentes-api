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
...

## API Documentation
```bash
{{base_project_url}}/docs
```
Example
```bash
http://127.0.0.1:8000/docs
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
    stocks/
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