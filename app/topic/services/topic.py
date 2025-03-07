from typing import Optional, List

from sqlalchemy import or_, select, and_

from app.topic.models import Topic
from app.topic.models.api_rule import ApiRule
from app.topic.schemas import FilterSchema
from app.topic.schemas.rule_schema import RuleSchema
from core.db import Transactional, session
from core.exceptions import (
    DuplicateTopicException,
    TopicNotFoundException,
)
from core.exceptions.topics import TaskNotFoundException


class TopicService:
    def __init__(self):
        ...

    async def get_topic_list(
        self,
        limit: int = 12,
        prev: Optional[int] = None,
    ) -> List[Topic]:
        query = select(Topic)

        if prev:
            query = query.where(Topic.id < prev)

        if limit > 12:
            limit = 12

        query = query.limit(limit)
        result = await session.execute(query)
        return result.scalars().all()

    @Transactional()
    async def create_topic(
        self, type: str, description: str
    ) -> Topic:

        query = select(Topic).where(or_(Topic.type == type))
        result = await session.execute(query)
        is_exist = result.scalars().first()
        if is_exist:
            raise DuplicateTopicException

        topic = Topic(type=type, description=description)
        session.add(topic)

        return topic


    async def get_topic_info(self, filter: FilterSchema = None) -> Topic:

        query = select(Topic).where(Topic.type == filter.type)

        if filter.description:
            query = query.where(Topic.description.ilike(f"%{filter.description}%"))

        result = await session.execute(query)
        topic = result.scalars().first()
        if not topic:
            raise TopicNotFoundException

        return topic

    @Transactional()
    async def create_task(
            self, rule: RuleSchema) -> str:
        topic = ApiRule(**rule.dict())
        session.add(topic)

        return topic

    async def get_task_info(
            self, task_id: str) -> str:
        query = select(ApiRule).filter(ApiRule.id == task_id)
        result = await session.execute(query)
        rule = result.scalars().first()

        if not rule:
            raise TaskNotFoundException(status_code=404, detail="Task not found")

        return rule

