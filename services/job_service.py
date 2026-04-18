from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from database.repositories import JobRepository
from models.job import Job
from models.schemas import JobCreate


class JobService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = JobRepository(session)

    async def create_job(self, job_data: JobCreate) -> Job:
        job = Job(
            title=job_data.title,
            department=job_data.department,
            description=job_data.description,
            required_skills=",".join(job_data.required_skills),
            min_experience_years=job_data.min_experience_years,
        )
        return await self.repo.create(job)

    async def list_jobs(self) -> List[Job]:
        jobs = await self.repo.list()
        # Convert required_skills from string to list and datetime to date for each job
        for job in jobs:
            if isinstance(job.required_skills, str):
                job.required_skills = job.required_skills.split(",") if job.required_skills else []
            if hasattr(job, 'created_at') and job.created_at:
                job.created_at = job.created_at.date()
        return jobs

    async def get_job(self, job_id: int) -> Job | None:
        job = await self.repo.get_by_id(job_id)
        if job:
            if isinstance(job.required_skills, str):
                job.required_skills = job.required_skills.split(",") if job.required_skills else []
            if hasattr(job, 'created_at') and job.created_at:
                job.created_at = job.created_at.date()
        return job
