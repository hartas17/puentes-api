import logging
import asyncio
from celery_task.celery_app import celery_app
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update
from app.topic.models.api_rule import ApiRule
from core.db.db import AsyncSessionLocal
from core.utils.rule_evaluator import RuleEvaluator
from app.weather.services.weather import WeatherProcessor
from app.market.services.market_processor import MarketProcessor
from app.sport.services.sport import SportProcessor
from app.flight.services.flight import FlightProcessor

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

SERVICE_MAP = {
    "weather": WeatherProcessor,
    "market": MarketProcessor,
    "sport": SportProcessor,
    "flights": FlightProcessor
}

async def process_rules():
    """Consulta la base de datos y evalúa reglas activas."""
    async with AsyncSessionLocal() as db:
        try:
            result = await db.execute(select(ApiRule).filter(ApiRule.active == True))
            rules = result.scalars().all()

            if not rules:
                logger.info("No hay reglas activas.")
                return

            for rule in rules:
                try:
                    logger.info(f" Evaluando regla: {rule.topic} | Condición: {rule.condition}")

                    service = SERVICE_MAP.get(rule.topic)
                    if not service:
                        raise ValueError(f" Topic '{rule.topic}' no tiene un servicio asociado.")

                    value = service.get_data(rule.query_params)
                    logger.info(f" Valor obtenido para {rule.topic}: {value}")

                    if RuleEvaluator.evaluate(value, rule.condition, rule.topic):
                        logger.info(f"Regla cumplida: {rule.topic} {rule.condition} (Actual: {value})")
                        await db.execute(
                            update(ApiRule)
                            .where(ApiRule.id == rule.id)
                            .values(active=False, feedback='Success', status=True, api_response = value.json())
                        )
                        await db.commit()
                        await RuleEvaluator.notify(rule.id)
                    else:
                        logger.info(f" Regla NO cumplida: {rule.topic} {rule.condition} (Actual: {value})")

                except Exception as e:
                    error_message = str(e)
                    await db.execute(
                        update(ApiRule)
                        .where(ApiRule.id == rule.id)
                        .values(active=False, feedback=error_message, status=False)
                    )
                    await db.commit()
                    await RuleEvaluator.notify(rule.id)
                    logger.error(f" Error en la regla {rule.id}: {error_message}")

        except Exception as e:
            error_message = str(e)
            await db.execute(
                update(ApiRule)
                .where(ApiRule.id == rule.id)
                .values(active=False, feedback=error_message, status=False)
            )
            await db.commit()
            await RuleEvaluator.notify(rule.id)
            logger.error(f" Error general en `process_rules`: {e}")

@celery_app.task
def check_rules():
    """Tarea Celery que llama a `process_rules()` de forma síncrona."""
    logger.info(" Task `check_rules` started...")

    loop = asyncio.get_event_loop()
    loop.run_until_complete(process_rules())

    logger.info(" Task `check_rules` finalizada.")
