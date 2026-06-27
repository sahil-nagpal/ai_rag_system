from qdrant_client import QdrantClient
from app.config.settings import settings
from qdrant_client.models import PointStruct,VectorParams,Distance
from app.utils.logger import Logger

logger = Logger.get_logger(__name__)
class QdrantService:
    def __init__(self):
        self.client = QdrantClient(settings.QUADRNT_URL)
        self.COLLECTIONS = {
            "finance_data":"FINANCE_DATA"
        }
    def health_check(self):
        return self.client.get_collections().collections
    
    def create_collection(self,collection_name):
        self.client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )
    def collection_exists(self,collection_name:str):
        collections = list(self.health_check())
        collection_names = [
            collection.name
            for collection in collections
        ]
        if collection_name not in collection_names:
            return False
        else:
            return True
    def insert_vector(self,
            vector_id : int,
            embedding :list,
            payload : dict,
            collection_name:str="FINANCE_DATA"          
        ):
        if not self.collection_exists(collection_name):
            self.create_collection(collection_name)
        self.client.upsert(
            collection_name,
            points = [
                PointStruct(
                    id = vector_id,
                    vector = embedding,
                    payload =payload
                )
            ]
        )
    def search_vectors(self,query_embedding:list,limit:int=5,collection_name:str="FINANCE_DATA" ):
        logger.info(f"searching for query embedding in vectors")
        results = self.client.query_points(
            collection_name = collection_name,
            query = query_embedding,
            limit = limit
        )
        return results.points


if __name__ == "__main__":
    qs = QdrantService()  