from typing import Optional, Any
from pydantic import BaseModel, Field
from datetime import datetime


class JobBase(BaseModel):
    name: str = Field(..., max_length=255)
    payload: Optional[Any] = None
    interval_seconds: Optional[int] = None


class JobCreate(JobBase):
    next_run_at: Optional[datetime] = None


class JobInDBBase(JobBase):
    id: int
    status: str
    last_run_at: Optional[datetime] = None
    next_run_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class Config:
    orm_mode = True


class Job(JobInDBBase):
    pass


class JobList(BaseModel):
    jobs: list[Job]
    total: int