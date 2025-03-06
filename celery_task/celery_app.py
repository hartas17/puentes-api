import logging

from celery import Celery

from app.flight.services.flight import FlightProcessor
from app.market.services.market_processor import MarketProcessor
from app.sport.services.sport import SportProcessor
from app.weather.services.weather import WeatherProcessor


logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

SERVICE_MAP = {
    "weather": WeatherProcessor,
    "market": MarketProcessor,
    "sport": SportProcessor,
    "flights": FlightProcessor
}


celery_app = Celery(
    "tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery_app.conf.beat_schedule = {
    "end-email-every-minute": {
        "task": "celery_task.worker.check_rules",
        'schedule': 10
    }
}

celery_app.conf.timezone = "UTC"
