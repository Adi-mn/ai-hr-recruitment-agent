from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get_session
from models.schemas import RecommendationRead, RecommendationRequest
from services.recommendation_service import RecommendationService

router = APIRouter(tags=["recommendations"])


@router.post("/", response_model=RecommendationRead, status_code=status.HTTP_200_OK)
async def recommend(
    request: RecommendationRequest,
    session: AsyncSession = Depends(get_session),
) -> RecommendationRead:
    service = RecommendationService(session)
    try:
        return await service.recommend(request)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
