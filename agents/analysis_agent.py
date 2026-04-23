import ollama


class AnalysisAgent:
    """
    Uses an LLM to analyze financial research data.
    """

    def analyze(self, research_data):

        stock_data = research_data["stock_data"]
        news = research_data["news"]
        knowledge = research_data["knowledge"]

        news_text = "\n".join([article["title"] for article in news])
        knowledge_text = "\n".join([doc["content"] for doc in knowledge])

        prompt = f"""
You are a financial research analyst.

Analyze the following company using the provided information.

Stock Data:
{stock_data}

Recent News:
{news_text}

Financial Knowledge Context:
{knowledge_text}

Provide a structured analysis including:

- Market Summary
- Bull Case
- Bear Case
- Key Catalysts
- Major Risks
- Overall Sentiment
"""

        response = ollama.chat(
            model="llama3.1",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response["message"]["content"]