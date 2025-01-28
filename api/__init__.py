from fastapi import APIRouter

from api.topic.v1.topic import topic_router as topic_v1_router

router = APIRouter()
router.include_router(topic_v1_router, prefix="/api/v1/topic", tags=["Topic"])

__all__ = ["router"]
