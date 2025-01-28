import uuid

from sqlalchemy import Column, Unicode, BigInteger, Boolean, DateTime
from sqlalchemy.dialects.postgresql import UUID
from core.db import Base
from core.db.mixins import TimestampMixin

class Topic(Base, TimestampMixin):
    __tablename__ = "topics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    type = Column(Unicode(255), nullable=False)
    description = Column(Unicode(255), nullable=True)
