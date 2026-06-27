from fastapi import APIRouter
from app.services.search_service.search import SearchService
from app.utils.logger import Logger

logger  = Logger.get_logger(__name__)
router = APIRouter(
    prefix="/research",
    tags = ["research"]
)
@router.get("/")
async def research(query:str):
    search_service = SearchService()
    logger.info(f"GET request for research with query :: {query}")
    return {
        "content":await search_service.research(query)
    }