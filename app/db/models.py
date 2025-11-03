from sqlalchemy import Column, Integer, String, DateTime, JSON, func
from .base import Base

class Job(Base):
    __tablename__ = 'jobs'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    payload = Column(JSON, nullable=True)
    status = Column(String(50), nullable=False, server_default='scheduled')
    last_run_at = Column(DateTime(timezone=True), nullable=True)
    next_run_at = Column(DateTime(timezone=True), nullable=True)
    interval_seconds = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
