from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from database.repositories import CandidateRepository
from models.candidate import Candidate
from models.schemas import CandidateCreate


class CandidateService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = CandidateRepository(session)

    async def create_candidate(self, candidate_data: CandidateCreate) -> Candidate:
        candidate = Candidate(
            first_name=candidate_data.first_name,
            last_name=candidate_data.last_name,
            email=candidate_data.email,
            skills=",".join(candidate_data.skills),
            experience_years=candidate_data.experience_years,
        )
        return await self.repo.create(candidate)

    async def list_candidates(self) -> List[Candidate]:
        candidates = await self.repo.list()
        # Convert skills from string to list and datetime to date for each candidate
        for candidate in candidates:
            if isinstance(candidate.skills, str):
                candidate.skills = candidate.skills.split(",") if candidate.skills else []
            if hasattr(candidate, 'created_at') and candidate.created_at:
                candidate.created_at = candidate.created_at.date()
        return candidates

    async def get_candidate(self, candidate_id: int) -> Candidate | None:
        candidate = await self.repo.get_by_id(candidate_id)
        if candidate:
            if isinstance(candidate.skills, str):
                candidate.skills = candidate.skills.split(",") if candidate.skills else []
            if hasattr(candidate, 'created_at') and candidate.created_at:
                candidate.created_at = candidate.created_at.date()
        return candidate
