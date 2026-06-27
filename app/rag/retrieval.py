from app.services.ai_services.embedding import EmbeddingService
from app.services.qdrant_service.qdrant import QdrantService
from app.utils.logger import Logger

logger = Logger.get_logger(__name__)
class RetrievalService:
    def __init__(self):
        self.embedding_service : EmbeddingService = EmbeddingService()
        self.qdrant_service : QdrantService = QdrantService()
    def retrieve(self,user_query):
        logger.info(f"starting retrieval process for user query {user_query}")
        embedding  = self.embedding_service.generate_embeddings(user_query)
        search_results = self.qdrant_service.search_vectors(embedding,5)
        logger.info(f"searching from database :: {len(search_results)}")
        formatted_results = []
        for result in search_results:
            formatted_results.append({
                "score": result.score,
                "payload": result.payload
            })
        logger.info(
            f"Found {len(formatted_results)} results"
        )
        return formatted_results