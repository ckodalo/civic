import uuid
from datetime import datetime, timedelta
from enum import Enum

from sqlalchemy import Column, String, Integer, Float, DateTime, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base

Base = declarative_base()



class Media(Base):
    __tablename__ = "media"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    incident_id = Column(UUID(as_uuid=True), nullable=False)

    media_type = Column(String, nullable=False)

    url = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)