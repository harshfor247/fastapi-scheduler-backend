# This file holds the scheduler orchestration. In production you would
# use celery, rq, or APScheduler with persistent storage. For the
# assignment we'll provide a simple placeholder that "executes" jobs.


import asyncio
from datetime import datetime
from app.db.models import Job
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud import job as crud_job


async def run_dummy_job(job: Job):
    # Dummy work — e.g., send email, crunch numbers
    await asyncio.sleep(0.1)
    # In real world we'd call external systems here
    return True


async def process_due_jobs(db: AsyncSession):
    # query jobs which are due etc. Placeholder
    # For this assignment we don't implement a full scheduler loop
    pass