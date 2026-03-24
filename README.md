# RAG Knowledge Base

A Retrieval-Augmented Generation (RAG) system that lets you upload documents (PDF or TXT) and ask questions about them. Built with ChromaDB for vector storage and Claude (Anthropic) for answer generation.

## Features

- Upload PDF or TXT documents via a web UI
- Automatically chunks and embeds documents into a local vector store
- Ask natural language questions and get answers grounded in your documents
- REST API powered by FastAPI

## Project Structure

```
.
├── api.py          # FastAPI app with /upload and /ask endpoints
├── rag.py          # RAG pipeline (retrieval + Claude generation)
├── embedder.py     # Document chunking and ChromaDB storage
├── pdf_loader.py   # PDF text extraction
├── config.py       # Configuration (loads .env)
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Quick Start

### With Docker (recommended)

1. Create a `.env` file with your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your_key_here
   ```

2. Build and run:
   ```bash
   docker compose up --build
   ```

3. Open [http://localhost:8002](http://localhost:8002) in your browser.

### Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file with your API key, then run:

```bash
uvicorn api:app --host 0.0.0.0 --port 8002
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Web UI |
| `POST` | `/upload` | Upload a PDF or TXT file |
| `POST` | `/ask` | Ask a question (`{"question": "..."}`) |

## Tech Stack

- [Anthropic Claude](https://www.anthropic.com/) — answer generation
- [ChromaDB](https://www.trychroma.com/) — local vector database
- [LangChain Text Splitters](https://python.langchain.com/) — document chunking
- [FastAPI](https://fastapi.tiangolo.com/) — REST API
- [pypdf](https://pypdf.readthedocs.io/) — PDF parsing
