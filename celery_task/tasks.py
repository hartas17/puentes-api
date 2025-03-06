from celery import Celery
import requests
from sqlalchemy.orm import Session

from app.topic.models.api_rule import ApiRule
from core.db.db import AsyncSessionLocal

celery = Celery("tasks", broker="redis://localhost:6379/0")

@celery.task
def execute_rule(rule_id: int):
    db: Session = AsyncSessionLocal()
    rule = db.query(ApiRule).filter(ApiRule.id == rule_id).first()

    if not rule:
        return

    response = requests.request(
        method=rule.method,
        url=rule.url,
        headers=rule.headers,
        params=rule.params
    )

    print(f"Response for {rule.topic}: {response.json()}")
    db.close()

def schedule_task(rule_id: int, interval: int):
    execute_rule.apply_async(args=[rule_id], countdown=interval, expires=interval * 2)
