from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.api.deps import get_db_dep
from app.crud import job as crud_job
from app.schemas.job import Job, JobCreate, JobList


router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/", response_model=JobList)
async def read_jobs(offset: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: AsyncSession = Depends(get_db_dep)):
    items, total = await crud_job.list_jobs(db, offset=offset, limit=limit)
    return {
    "jobs": items,
    "total": total,
    }


@router.get("/{job_id}", response_model=Job)
async def read_job(job_id: int, db: AsyncSession = Depends(get_db_dep)):
    db_job = await crud_job.get_job(db, job_id)
    if not db_job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return db_job


@router.post("/", response_model=Job, status_code=status.HTTP_201_CREATED)
async def create_job(job_in: JobCreate, db: AsyncSession = Depends(get_db_dep)):
    job = await crud_job.create_job(db, job_in=job_in)
    return job