
from sentence_transformers import SentenceTransformer
from app.utils.logger import Logger

logger = Logger.get_logger(__name__)

class EmbeddingService:
    def __init__(self):
        logger.info(f"initializing Embedding service fetching model ")
        self.model = SentenceTransformer(
            "BAAI/bge-small-en-v1.5"
        )
        logger.info(f"successully initilied model")

    def generate_embeddings(self,text:str):
        try:
            embedding  = self.model.encode(text,normalize_embeddings=True)
            return embedding.tolist()
        except Exception as e:
            logger.info(f"error in generate embeddings :: {str(e)}")