import requests
import xml.etree.ElementTree as ET


class NewsFetcher:

    def get_news(self, query: str, limit: int = 5):

        url = f"https://news.google.com/rss/search?q={query}+stock&hl=en-US&gl=US&ceid=US:en"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers)

        root = ET.fromstring(response.content)

        articles = []

        for item in root.findall(".//item")[:limit]:

            article = {
                "title": item.find("title").text,
                "summary": item.find("description").text,
                "link": item.find("link").text,
                "published": item.find("pubDate").text
            }

            articles.append(article)

        return articles