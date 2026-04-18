from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get_session
from models.schemas import JobCreate, JobRead
from services.job_service import JobService

router = APIRouter(tags=["jobs"])


@router.post("/", response_model=JobRead, status_code=status.HTTP_201_CREATED)
async def create_job(
    job_data: JobCreate,
    session: AsyncSession = Depends(get_session),
) -> JobRead:
    service = JobService(session)
    return await service.create_job(job_data)


@router.get("/", response_model=List[JobRead])
async def list_jobs(session: AsyncSession = Depends(get_session)) -> List[JobRead]:
    service = JobService(session)
    return await service.list_jobs()
