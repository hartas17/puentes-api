import uuid

from sqlalchemy import Column, Integer, String, JSON, Boolean, Float
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID


class ApiRule(Base):
    __tablename__ = "api_rules"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    topic = Column(String, index=True)  # "weather", "market", "sport", "flights"
    source = Column(String, nullable=True)
    query_params = Column(JSON, default={})
    condition = Column(JSON, default={})
    active = Column(Boolean, default=False)
    feedback = Column(String, nullable=True)
