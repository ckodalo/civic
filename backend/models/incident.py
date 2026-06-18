import uuid
from datetime import datetime, timedelta
from enum import Enum

from sqlalchemy import Column, String, Integer, Float, DateTime, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class CategoryEnum(str, Enum):
    safety = "safety"
    infrastructure = "infrastructure"
    health = "health"
    governance = "governance"
    other = "other"


class StatusEnum(str, Enum):
    active = "active"
    archived = "archived"
    flagged = "flagged"


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    user_id = Column(UUID(as_uuid=True), nullable=True)

    title = Column(String, nullable=True)

    description = Column(String, nullable=False)

    category = Column(SQLEnum(CategoryEnum), nullable=False)

    severity = Column(Integer, nullable=False)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    expires_at = Column(DateTime, nullable=False)

    status = Column(SQLEnum(StatusEnum), default=StatusEnum.active, nullable=False)

    def set_expiry_from_severity(self):
        """Rule-based expiry (can be called after creation)"""
        now = datetime.utcnow()

        if self.severity == 5:
            self.expires_at = now + timedelta(hours=72)
        elif self.severity == 4:
            self.expires_at = now + timedelta(hours=48)
        elif self.severity == 3:
            self.expires_at = now + timedelta(hours=36)
        elif self.severity == 2:
            self.expires_at = now + timedelta(hours=24)
        else:
            self.expires_at = now + timedelta(hours=12)