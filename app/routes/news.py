from fastapi import APIRouter
from app.services.news_service.news_service import news_processor
from app.utils.logger import Logger

logger  = Logger.get_logger(__name__)
router = APIRouter(
    prefix="/news",
    tags = ["news"]
)
@router.get("/{ticker}")
async def get_news(ticker:str):
    logger.info("GET request for news with ticker :: {ticker}")
    return await news_processor.fetch_stock_news(ticker)