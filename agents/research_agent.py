from tools.market_data import MarketDataTool
from tools.news_fetcher import NewsFetcher
from rag.retriever import Retriever


class ResearchAgent:
    """
    Responsible for gathering all research data
    about a company or stock ticker.
    """

    def __init__(self):

        self.market_tool = MarketDataTool()
        self.news_tool = NewsFetcher()
        self.retriever = Retriever("D:/Freelance/Portfolio/ai-financial-research-agent/rag/knowledge_base")

    def research(self, ticker: str, company_name: str):
        """
        Gather market data, news, and relevant knowledge.
        """

        print("\nCollecting market data...")
        stock_data = self.market_tool.get_stock_data(ticker)

        print("Fetching news...")
        news = self.news_tool.get_news(company_name)

        print("Retrieving financial knowledge...")
        knowledge = self.retriever.retrieve(company_name)

        research_data = {
            "stock_data": stock_data,
            "news": news,
            "knowledge": knowledge
        }

        return research_data