from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get_session
from models.schemas import CandidateCreate, CandidateRead
from services.candidate_service import CandidateService

router = APIRouter(tags=["candidates"])


@router.post("/", response_model=CandidateRead, status_code=status.HTTP_201_CREATED)
async def create_candidate(
    candidate_data: CandidateCreate,
    session: AsyncSession = Depends(get_session),
) -> CandidateRead:
    try:
        service = CandidateService(session)
        return await service.create_candidate(candidate_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@router.get("/", response_model=List[CandidateRead])
async def list_candidates(session: AsyncSession = Depends(get_session)) -> List[CandidateRead]:
    try:
        service = CandidateService(session)
        return await service.list_candidates()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
