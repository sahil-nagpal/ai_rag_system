from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)
@router.get("/")
async def health_router():
    return {
        "status":"healthy"
    }