from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.candidate import Candidate
from models.job import Job


class CandidateRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, candidate: Candidate) -> Candidate:
        self.session.add(candidate)
        await self.session.commit()
        await self.session.refresh(candidate)
        return candidate

    async def list(self) -> List[Candidate]:
        result = await self.session.execute(select(Candidate))
        return result.scalars().all()

    async def get_by_id(self, candidate_id: int) -> Candidate | None:
        result = await self.session.execute(select(Candidate).where(Candidate.id == candidate_id))
        return result.scalars().first()


class JobRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, job: Job) -> Job:
        self.session.add(job)
        await self.session.commit()
        await self.session.refresh(job)
        return job

    async def list(self) -> List[Job]:
        result = await self.session.execute(select(Job))
        return result.scalars().all()

    async def get_by_id(self, job_id: int) -> Job | None:
        result = await self.session.execute(select(Job).where(Job.id == job_id))
        return result.scalars().first()
