import logging

from typing import List, Dict
from fastapi import APIRouter, Depends, Query

from app.topic.schemas import (
    ExceptionResponseSchema,
    GetTopicInfoResponseSchema,
    CreateTopicResponseSchema,
    FilterSchema
)
from app.topic.services import TopicService
from app.topic.services.topic_processor import TopicProcessorFactory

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
    "/query/",
    response_model=Dict,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_topic_info(
    request: FilterSchema,
):
    processor = await TopicProcessorFactory.get_processor(request)
    result = await processor.process()
    return  result
