# RAG Q&A Support Bot

## Overview
This project implements a Retrieval Augmented Generation (RAG) support bot.  
It crawls website content, cleans text, creates embeddings, stores them in a vector database, and provides an API to answer user questions using retrieved content.

## RAG Pipeline
Website → Crawl → Clean → Chunk → Embedding → Vector DB → Retrieval → API Response

## Technologies Used
- Python 3.11
- FastAPI
- BeautifulSoup
- Sentence Transformers
- FAISS Vector Database
- Uvicorn

## Setup Instructions

Create virtual environment:
python3.11 -m venv venv
source venv/bin/activate

Install dependencies:
pip install fastapi uvicorn requests beautifulsoup4 faiss-cpu sentence-transformers

## Run Steps

1. Crawl website:
python crawler.py

2. Build vector index:
python build_index.py

3. Start API server:
uvicorn rag_api:app --reload

## API Usage

Endpoint:
GET /ask?q=your_question

Example:
http://127.0.0.1:8000/ask?q=about

## Testing
API tested using:
- Browser
- curl
- FastAPI server logs

## Limitations
- Single-page crawler
- No multi-site recursion
- Retrieval-only RAG (no LLM generation layer)

## Future Improvements
- Multi-page crawling
- LLM answer generation layer
- Metadata filtering
- UI frontend
Project submission for RAG guided assignment.

