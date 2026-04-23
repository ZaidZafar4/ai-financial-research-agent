import yfinance as yf
import pandas as pd


class MarketDataTool:
    """
    Tool responsible for fetching stock market data
    using yfinance.
    """

    def get_stock_data(self, ticker: str):
        """
        Fetch key financial data for a stock ticker.
        """

        stock = yf.Ticker(ticker)

        info = stock.info

        data = {
            "company_name": info.get("longName"),
            "ticker": ticker,
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "market_cap": info.get("marketCap"),
            "current_price": info.get("currentPrice"),
            "forward_pe": info.get("forwardPE"),
            "trailing_pe": info.get("trailingPE"),
            "revenue_growth": info.get("revenueGrowth"),
            "profit_margins": info.get("profitMargins")
        }

        return data