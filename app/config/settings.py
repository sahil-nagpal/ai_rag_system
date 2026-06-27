import os 
from dotenv import load_dotenv

load_dotenv()
class Settings:
    FINHUBB_API_KEY = os.getenv("FINHUBB_API_KEY")
    FINHUBB_API_URL = os.getenv("FINHUBB_API_URL")
    QUADRNT_URL = os.getenv("http://localhost:6333/")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
settings = Settings()