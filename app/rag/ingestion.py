
from app.services.ai_services.embedding import EmbeddingService
from app.services.qdrant_service.qdrant import QdrantService
from typing import List,Dict
from app.utils.logger import Logger
logger = Logger.get_logger(__name__)
class IngestionService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.qdrant_service = QdrantService()
    async def ingest_articles(self,articles:List[Dict[str,any]]):
        logger.info(f"ingestion for total of {len(articles)} articles")
        for index, article in enumerate(articles):
            combined_text = f"""
            Title : {article.get("title")}
            content : {article.get("content")}
            """
            embeddings = self.embedding_service.generate_embeddings(combined_text)
            self.qdrant_service.insert_vector(
                index,embeddings,article
            )