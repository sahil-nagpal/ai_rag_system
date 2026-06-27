import ollama

from app.utils.logger import Logger


logger = Logger.get_logger(__name__)


class LLMService:

    async def generate_response(
        self,
        prompt: str
    ):

        logger.info("Generating AI response")

        response = ollama.chat(

            model="tinyllama",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]