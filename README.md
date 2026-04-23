# AI Financial Market Research Agent

## Overview

The **AI Financial Market Research Agent** is a Python-based multi-agent system designed to simulate a real-world financial research workflow. The system collects market data, retrieves relevant financial knowledge through Retrieval-Augmented Generation (RAG), analyzes the information using a large language model, and generates a structured investment research report.

This project demonstrates core AI engineering concepts including:

* Multi-agent architecture
* Retrieval-Augmented Generation (RAG)
* Financial data ingestion
* Semantic search with vector databases
* LLM-powered analysis
* Automated report generation

The system is designed as a modular research pipeline similar to tools used in fintech and investment analysis environments.

---

# System Architecture

The system follows a modular pipeline where each agent performs a specific role.

```
User Input
   ↓
Research Agent
   ↓
Market Data Tool + News Fetcher + RAG Knowledge Retrieval
   ↓
Analysis Agent (LLM Reasoning)
   ↓
Report Agent
   ↓
Structured Investment Report
```

---

# Agents

## Research Agent

The Research Agent is responsible for gathering raw information required for analysis.

It collects:

* Stock market data using `yfinance`
* Recent financial news using Google News RSS
* Financial knowledge retrieved from the RAG knowledge base

Output structure:

```
{
  "stock_data": {...},
  "news": [...],
  "knowledge": [...]
}
```

---

## Analysis Agent

The Analysis Agent uses **Llama 3.1 via Ollama** to analyze the collected research data.

The agent evaluates:

* Market position
* Growth potential
* Bullish factors
* Bearish factors
* Key catalysts
* Major risks

The output is a structured investment analysis.

---

## Report Agent

The Report Agent formats the analysis and generates a Markdown research report saved to the `output` folder.

Example output:

```
output/microsoft_analysis.md
```

The report contains sections such as:

* Market Summary
* Bull Case
* Bear Case
* Key Catalysts
* Risks
* Investment Outlook

---

# RAG System

The project implements a **Retrieval-Augmented Generation pipeline** to provide financial knowledge context to the language model.

Components:

* Knowledge documents
* Embedding model
* Vector database
* Semantic retriever

The system uses:

* **Sentence Transformers** for embeddings
* **FAISS** for vector similarity search

---

## Knowledge Base

The knowledge base contains financial and industry-related documents including:

* Semiconductor industry overview
* Cloud computing market
* Artificial intelligence infrastructure
* Profit margin interpretation
* Price-to-earnings ratio
* Market cycles
* Competitive moats
* Industry competition
* Revenue growth analysis
* Valuation frameworks

These documents provide conceptual knowledge that helps the model perform deeper reasoning during analysis.

---

## Document Chunking

To improve retrieval quality, the system splits documents into smaller segments before generating embeddings.

Pipeline:

```
Knowledge Documents
      ↓
Text Chunking (~200 words)
      ↓
Embeddings (Sentence Transformers)
      ↓
FAISS Vector Database
      ↓
Semantic Retrieval
```

Chunking allows the retriever to match more precise concepts instead of entire documents.

---

# Technology Stack

Language

* Python

Libraries

* yfinance
* requests
* pandas
* sentence-transformers
* FAISS
* ollama

AI Model

* Llama 3.1 (via Ollama)

---

# Project Structure

```
ai-financial-research-agent/

agents/
    research_agent.py
    analysis_agent.py
    report_agent.py

tools/
    market_data.py
    news_fetcher.py

rag/
    embedder.py
    vector_store.py
    retriever.py
    knowledge_base/

output/

main.py
requirements.txt
README.md
```

---

# Running the System

Start the program:

```
python main.py
```

The system will prompt for:

```
Enter Company Name:
Enter Stock Ticker Symbol:
```

Example:

```
Enter Company Name: Microsoft
Enter Stock Ticker Symbol: MSFT
```

The pipeline will then:

1. Fetch stock market data
2. Retrieve recent financial news
3. Retrieve relevant financial knowledge
4. Analyze the company using the LLM
5. Generate a structured investment report

The report will be saved in the `output` directory.

---

# Example Output

```
output/microsoft_analysis.md
```

Example report sections:

```
Market Summary
Bull Case
Bear Case
Key Catalysts
Major Risks
Investment Outlook
```

---

# Key Features

* Modular multi-agent architecture
* Retrieval-Augmented Generation (RAG)
* Semantic vector search using FAISS
* AI-powered financial analysis
* Automated Markdown report generation
* Expandable financial knowledge base

---

# Future Improvements

Potential improvements for expanding this project include:

* Implement semantic document chunking with overlapping windows
* Improve retrieval queries using sector and industry metadata
* Persist the FAISS vector index for faster startup
* Expand the financial knowledge base with additional industry documents
* Add citation references for retrieved knowledge sources
* Implement logging using Python's `logging` module
* Support comparative analysis of multiple companies
* Add financial data from additional APIs
* Build a web interface for interactive research queries

---

# Educational Purpose

This project is designed as a **portfolio project demonstrating practical AI engineering skills** in:

* RAG system design
* LLM orchestration
* financial data pipelines
* vector databases
* multi-agent architectures

The goal is to simulate how modern AI systems are built for research and decision support.

---

# License

This project is intended for educational and portfolio use.
