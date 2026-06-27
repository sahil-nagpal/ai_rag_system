
from datetime  import datetime , timedelta
from urllib.parse import urljoin
from app.config.settings import settings
from app.utils.http_client import http_client
from app.utils.logger import Logger
from typing import List,Dict

logger = Logger.get_logger(__name__)
class News_Processor:
    def __init__(self):
        self.API_BASE_URL = settings.FINHUBB_API_URL
        self.API_TOKEN = settings.FINHUBB_API_KEY
        self.ENDPOINT = "company-news"
        self.NEWS_URL = urljoin(self.API_BASE_URL,self.ENDPOINT)
    def _clean_news_data(self,news:List[Dict[str,any]],ticker:str):
        cleaned_articles = []
        for article in news:
            summary = article.get("summary","")
            if len(summary) < 50:
                continue
            cleaned_articles.append({
                "ticker":ticker,
                "title": article.get("headline"),
                "content": summary,
                "source": article.get("source"),
                "url": article.get("url"),
                "published_at": article.get("datetime")
            })
        return cleaned_articles

    async def fetch_stock_news(self,ticker:str):
        try:
            logger.info(f"Fetching stock news with ticker :::{ticker} ")
            today = datetime.now()
            one_week_ago = today - timedelta(days=7)
            params = {
                "symbol":ticker,
                "from":one_week_ago.strftime("%Y-%m-%d"),
                "to":today.strftime("%Y-%m-%d"),
                "token":self.API_TOKEN
            }
            logger.info(f"Fetching stock news with from {one_week_ago} to {today}")
            news = await http_client.get(self.NEWS_URL,params)
            logger.info(f"Fetched {len(news)} for ticker :: {ticker}")
            cleaned_news = self._clean_news_data(news,ticker)
            return cleaned_news
        except Exception as e:
            logger.error(f"Error while fetching news {str(e)}")

    
news_processor = News_Processor()