import logging

from typing import List, Dict
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.flight.schemas.flight_filter import FlightFilterSchema
from app.market.schemas.market import MarketFilterSchema
from app.sport.schemas.sport_filter import SportFilterSchema
from app.topic.enums.topics import TopicEnum
from app.topic.models.api_rule import ApiRule
from app.topic.schemas import (
    ExceptionResponseSchema,
    GetTopicInfoResponseSchema,
    CreateTopicResponseSchema,
    FilterSchema
)
from app.topic.schemas.rule_schema import RuleSchema
from app.topic.services import TopicService
from app.topic.services.topic_processor import TopicProcessorFactory
from app.weather.schemas.weather import WeatherRequestSchema
from core.db import session
from core.db.db import get_db

topic_router = APIRouter()


@topic_router.get(
    "",
    response_model=List[GetTopicInfoResponseSchema],
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_user_list(
    limit: int = Query(10, description="Limit"),
    prev: int = Query(None, description="Prev ID"),
):
    return await TopicService().get_topic_list(limit=limit, prev=prev)


@topic_router.post(
    "",
    response_model=GetTopicInfoResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def create_user(request: CreateTopicResponseSchema):
    await TopicService().create_topic(**request.dict())
    return {"type": request.type, "nickname": request.description}


@topic_router.post(
    "/query/sport",
    response_model=Dict,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_topic_info(
    request: SportFilterSchema,
):
    processor = await TopicProcessorFactory.get_processor(request, TopicEnum.SPORTS.value)
    result = await processor.process()
    return  result


@topic_router.post(
    "/query/weather",
    response_model=Dict,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_topic_info(
    request: WeatherRequestSchema,
):
    processor = await TopicProcessorFactory.get_processor(request, TopicEnum.WEATHER.value)
    result = await processor.process()
    return  result


@topic_router.post(
    "/query/market",
    response_model=Dict,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_market_info(request: MarketFilterSchema):
    processor = await TopicProcessorFactory.get_processor(request, TopicEnum.MARKET.value)
    result = await processor.process()
    return result


@topic_router.post(
    "/query/flight",
    response_model=Dict,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_flight_info(request: FlightFilterSchema):
    processor = await TopicProcessorFactory.get_processor(request, TopicEnum.FLIGHTS.value)
    result = await processor.process()
    return result


@topic_router.post("/rules/")
async def create_rule(rule: RuleSchema, db: Session = Depends(get_db)):
    await TopicService().create_task(rule)
    return {"success": True}


@topic_router.get("/tasks/{task_id}", response_model=dict)
async def get_task_status(task_id: str):
    """
    Retrieves the status of a tracked async task.
    """
    rule = await TopicService().get_task_info(task_id)

    return {
        "id": rule.id,
        "topic": rule.topic,
        "source": rule.source,
        "query_params": rule.query_params,
        "condition": rule.condition,
        "active": rule.active,
        "feedback": rule.feedback,  # Puede contener errores o logs
        "last_checked": rule.updated_at if hasattr(rule, "updated_at") else None
    }