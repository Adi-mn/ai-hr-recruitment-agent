from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from agents.recommendation_agent import RecommendationAgent
from database.repositories import CandidateRepository, JobRepository
from models.schemas import RecommendationRead, RecommendationRequest


class RecommendationService:
    def __init__(self, session: AsyncSession) -> None:
        self.candidate_repo = CandidateRepository(session)
        self.job_repo = JobRepository(session)
        self.agent = RecommendationAgent()

    async def recommend(self, payload: RecommendationRequest) -> RecommendationRead:
        candidate = await self.candidate_repo.get_by_id(payload.candidate_id)
        job = await self.job_repo.get_by_id(payload.job_id)

        if not candidate or not job:
            raise ValueError("Candidate or job not found.")

        candidate_skills = [skill.strip() for skill in candidate.skills.split(",") if skill.strip()]
        required_skills = [skill.strip() for skill in job.required_skills.split(",") if skill.strip()]

        score, details = await self.agent.score_match(
            candidate_skills=candidate_skills,
            required_skills=required_skills,
            experience_years=candidate.experience_years,
            min_experience=job.min_experience_years,
        )

        return RecommendationRead(
            candidate_id=candidate.id,
            job_id=job.id,
            score=score,
            match_details=details,
        )
