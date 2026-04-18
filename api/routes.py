from fastapi import APIRouter

from api.ats import router as ats_router
from api.candidates import router as candidate_router
from api.health import router as health_router
from api.jobs import router as job_router
from api.recommendations import router as recommendation_router

api_router = APIRouter()

api_router.include_router(health_router, prefix="/health")
api_router.include_router(candidate_router, prefix="/candidates")
api_router.include_router(job_router, prefix="/jobs")
api_router.include_router(recommendation_router, prefix="/recommendations")
api_router.include_router(ats_router, prefix="/ats")
