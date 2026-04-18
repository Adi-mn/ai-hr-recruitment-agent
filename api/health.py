from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/status")
async def status() -> dict:
    return {"status": "ok", "service": "AI HR Recruitment System"}
