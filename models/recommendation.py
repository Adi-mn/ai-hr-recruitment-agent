from pydantic import BaseModel
from typing import List


class RecommendationResult(BaseModel):
    candidate_id: int
    job_id: int
    score: float
    match_details: List[str]

    class Config:
        from_attributes = True
