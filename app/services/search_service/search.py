from app.rag.retrieval import RetrievalService
from app.rag.prompt_builder import PromptBuilder
from app.services.llm_services.llm_service import LLMService
from app.utils.logger import Logger

logger = Logger.get_logger(__name__)
class SearchService:
    def __init__(self):
        self.retrieval_service = RetrievalService()
        self.llm_service = LLMService()
    def _retrieve_results(self,query):
        results = self.retrieval_service.retrieve(query)
        return results
    async def research(self,query):
        retrieval_results = self._retrieve_results(query)
        prompt = PromptBuilder.build_research_prompt(query,retrieval_results)
        results = await self.llm_service.generate_response(prompt)
        return results

