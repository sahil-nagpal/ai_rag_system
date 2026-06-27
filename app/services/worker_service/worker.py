
from app.services.news_service.news_service import News_Processor
from app.services.qdrant_service.qdrant import QdrantService
from app.services.ai_services.embedding import EmbeddingService
from app.rag.ingestion import IngestionService
from app.utils.logger import Logger

logger = Logger.get_logger(__name__)
class WorkerService:
    def __init__(self):
        self.news_processor = News_Processor()
        self.embeeding_service = EmbeddingService()
        self.qdrant_service = QdrantService()
        self.ingestion_service = IngestionService()
    async def run_worker(self):
        symbols = ["GOOGL"]
        for symbol in symbols:
            articles = await self.news_processor.fetch_stock_news(symbol)
            logger.info(f"{len(articles)} articles for symbol {symbol}")
            await self.ingestion_service.ingest_articles(articles)