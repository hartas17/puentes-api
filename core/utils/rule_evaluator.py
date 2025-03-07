import requests
import logging
from typing import Dict
from sqlalchemy.future import select

from app.flight.enums.flight_status import FlightStatusEnum
from core.config import config
from core.db.db import AsyncSessionLocal
from app.topic.models.api_rule import ApiRule

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

class RuleEvaluator:
    @staticmethod
    def evaluate(value: float, condition: Dict[str, str], type: str) -> bool:
        """Evaluates the retrieved value against the stored condition."""
        operators = {
            "eq": "==",
            "neq": "!=",
            "gt": ">",
            "gte": ">=",
            "lt": "<",
            "lte": "<="
        }

        operator = operators.get(condition["operator"])
        if not operator:
            raise ValueError(f"Invalid operator: {condition['operator']}")

        threshold = condition["value"]

        # Convert flight status strings to numerical values
        if type == 'flights':
            if isinstance(value, str):
                value = FlightStatusEnum.get_value(value)
                if value is None:
                    raise ValueError(f"Invalid flight status: {condition['value']}")

            if isinstance(threshold, str):
                threshold = FlightStatusEnum.get_value(threshold)
                if threshold is None:
                    raise ValueError(f"Invalid flight status: {condition['value']}")
        else:
            threshold = float(condition["value"])
        return eval(f"{value} {operator} {threshold}")

    @staticmethod
    async def notify(task_id: int):
        """Fetches the rule from DB and sends it as a POST request to the given endpoint."""
        endpoint_url = config.PUENTES_URL
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(ApiRule).filter(ApiRule.id == task_id))
            rule = result.scalars().first()

            if not rule:
                logger.warning(f" No se encontró la regla con ID {task_id}.")
                return

            rule_data = {
                "id": str(rule.id),
                "topic": rule.topic,
                "source": rule.source,
                "query_params": rule.query_params,
                "condition": rule.condition,
                "active": rule.active,
                "feedback": rule.feedback
            }

        try:
            response = requests.post(endpoint_url, json=rule_data, timeout=10)
            response.raise_for_status()
            logger.info(f" Notificación enviada con éxito a {endpoint_url}: {response.json()}")
        except requests.exceptions.RequestException as e:
            logger.error(f" Error al enviar notificación: {str(e)}")
