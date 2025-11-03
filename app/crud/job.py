from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import datetime
from app.db.models import Job
from app.schemas.job import JobCreate


async def create_job(db: AsyncSession, *, job_in: JobCreate) -> Job:
    job = Job(
    name=job_in.name,
    payload=job_in.payload,
    interval_seconds=job_in.interval_seconds,
    next_run_at=job_in.next_run_at,
    )
    db.add(job)
    await db.commit()
    await db.refresh(job)
    return job


async def get_job(db: AsyncSession, job_id: int) -> Optional[Job]:
    result = await db.execute(select(Job).where(Job.id == job_id))
    return result.scalar_one_or_none()


async def list_jobs(db: AsyncSession, offset: int = 0, limit: int = 100):
    result = await db.execute(select(Job).offset(offset).limit(limit))
    items = result.scalars().all()
    total = len(items)
    return items, total