# Enterprise Hybrid RAG System

An Enterprise Retrieval-Augmented Generation (RAG) system that answers questions from organizational policy documents using hybrid retrieval, metadata filtering, Cross-Encoder reranking, and LLM-based answer generation.

## Project Overview

This project implements an Enterprise Hybrid RAG pipeline using three organizational documents:

- LUMS Administrative Staff Leave Policy
- University of Portsmouth Information Security Policy
- University of Lahore Employee Handbook

Users can select a specific document or search across all available documents and receive context-grounded answers with source citations.

## Key Features

- PDF text extraction and document chunking
- Overlapping text chunks
- Semantic embeddings using Sentence Transformers
- Persistent vector storage using ChromaDB
- Keyword retrieval using BM25
- Hybrid retrieval using Reciprocal Rank Fusion (RRF)
- Metadata-based document filtering
- Cross-Encoder reranking
- LLM-based answer generation using Groq
- Context-grounded responses
- Source and chunk-level citations

## System Architecture

PDF Documents  
↓  
Text Extraction  
↓  
Document Chunking  
↓  
Embedding Generation  
↓  
ChromaDB Vector Database  
↓  
Vector Search + BM25 Search  
↓  
Reciprocal Rank Fusion (RRF)  
↓  
Cross-Encoder Reranking  
↓  
Context Construction  
↓  
Groq LLM  
↓  
Grounded Answer with Citations

## Technologies Used

- Python
- ChromaDB
- Sentence Transformers
- BM25
- Cross-Encoder
- Groq API
- PyMuPDF
- python-dotenv

## Project Structure

```text
Hybrid-RAG/
│
├── data/
│   ├── chunks.json
│   ├── embedded_chunks.json
│   └── chroma_db/
│
├── documents/
│   └── PDF policy documents
│
├── src/
│   ├── embeddings/
│   ├── evaluation/
│   ├── generation/
│   │   └── answer_generator.py
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   ├── bm25_search.py
│   │   ├── hybrid_search.py
│   │   └── reranker.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Hybrid-RAG
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Groq API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never upload your `.env` file to GitHub.

## Execution

Run the application from the project root:

```bash
python src/main.py
```

Select a document:

- `1` — LUMS Leave Policy
- `2` — Portsmouth Information Security Policy
- `3` — UOL Employee Handbook
- `0` — Search All Documents

Enter your question to receive an answer based on the selected document collection.

## Retrieval Method

The system combines two retrieval approaches:

**1. Semantic Search**

Sentence Transformer embeddings are used to retrieve semantically relevant document chunks from ChromaDB.

**2. BM25 Search**

BM25 retrieves documents based on keyword relevance.

**3. Reciprocal Rank Fusion**

RRF combines the rankings from semantic and keyword retrieval.

**4. Cross-Encoder Reranking**

A Cross-Encoder evaluates query-document relevance and reorders the retrieved candidates.

## Answer Generation

The retrieved document chunks are passed as context to the Groq-hosted LLM.

The generation prompt instructs the model to:

- Answer using only the retrieved context.
- Avoid inventing information.
- Identify missing information.
- Provide source citations.

## Metadata Filtering

Users can restrict retrieval to a selected organization or search across all available documents.

## Security

- API credentials are stored in environment variables.
- The `.env` file should not be committed to GitHub.

## Author

Developed as an academic practical implementation of an Enterprise Hybrid Retrieval-Augmented Generation system.# Enterprise Hybrid RAG System

An Enterprise Retrieval-Augmented Generation (RAG) system that answers questions from organizational policy documents using hybrid retrieval, metadata filtering, Cross-Encoder reranking, and LLM-based answer generation.

## Project Overview

This project implements an Enterprise Hybrid RAG pipeline using three organizational documents:

- LUMS Administrative Staff Leave Policy
- University of Portsmouth Information Security Policy
- University of Lahore Employee Handbook

Users can select a specific document or search across all available documents and receive context-grounded answers with source citations.

## Key Features

- PDF text extraction and document chunking
- Overlapping text chunks
- Semantic embeddings using Sentence Transformers
- Persistent vector storage using ChromaDB
- Keyword retrieval using BM25
- Hybrid retrieval using Reciprocal Rank Fusion (RRF)
- Metadata-based document filtering
- Cross-Encoder reranking
- LLM-based answer generation using Groq
- Context-grounded responses
- Source and chunk-level citations
- FastAPI REST API
- Interactive Swagger UI for API testing

## System Architecture

PDF Documents  
↓  
Text Extraction  
↓  
Document Chunking  
↓  
Embedding Generation  
↓  
ChromaDB Vector Database  
↓  
Vector Search + BM25 Search  
↓  
Reciprocal Rank Fusion (RRF)  
↓  
Cross-Encoder Reranking  
↓  
Context Construction  
↓  
Groq LLM  
↓  
Grounded Answer with Citations

## Technologies Used

- Python
- ChromaDB
- Sentence Transformers
- BM25
- Cross-Encoder
- Groq API
- PyMuPDF
- python-dotenv
- FastAPI
- Uvicorn
- Pydantic

## Project Structure

```text
Enterprise-Hybrid-RAG-System/
│
├── api.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── chunks.json
│   ├── embedded_chunks.json
│   └── chroma_db/
│
├── documents/
│   └── PDF policy documents
│
├── src/
│   ├── embeddings/
│   ├── evaluation/
│   ├── generation/
│   │   └── answer_generator.py
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   ├── bm25_search.py
│   │   ├── hybrid_search.py
│   │   └── reranker.py
│   └── main.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AlishbaNoman/Enterprise-Hybrid-RAG-System.git
cd Enterprise-Hybrid-RAG-System
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Groq API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never upload your `.env` file to GitHub.

## Running the RAG Application

Run the application from the project root:

```bash
python src/main.py
```

Select a document:

- `1` — LUMS Leave Policy
- `2` — Portsmouth Information Security Policy
- `3` — UOL Employee Handbook
- `0` — Search All Documents

Enter your question to receive an answer based on the selected document collection.

## FastAPI REST API

The project also provides a REST API using FastAPI. It allows users to submit questions and receive answers from the Hybrid RAG pipeline through HTTP requests.

### Start the API Server

Run this command from the project root:

```bash
uvicorn api:app --reload
```

The API server will start locally at:

```text
http://127.0.0.1:8000
```

### Swagger UI Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Swagger UI provides an interactive interface for exploring and testing the API endpoints.

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/health` | Health check |
| POST | `/ask` | Submit a question to the Hybrid RAG system |

### Example API Request

Use the `POST /ask` endpoint with this JSON request:

```json
{
  "question": "How many casual leaves are employees entitled to?",
  "document": "LUMS"
}
```

Supported document selections:

- `LUMS`
- `Portsmouth`
- `UOL`
- `All`

### Example API Response

```json
{
  "status": "success",
  "question": "How many casual leaves are employees entitled to?",
  "selected_document": "LUMS",
  "answer": "Employees are entitled to ten (10) working days of casual leave each year on a pro-rata basis.",
  "sources": [
    "Source 1: LUMS_Leave_Policy.txt"
  ]
}
```

The API returns the generated answer along with its cited sources.

## Retrieval Method

The system combines two retrieval approaches:

**1. Semantic Search**

Sentence Transformer embeddings are used to retrieve semantically relevant document chunks from ChromaDB.

**2. BM25 Search**

BM25 retrieves documents based on keyword relevance.

**3. Reciprocal Rank Fusion**

RRF combines the rankings from semantic and keyword retrieval.

**4. Cross-Encoder Reranking**

A Cross-Encoder evaluates query-document relevance and reorders the retrieved candidates.

## Answer Generation

The retrieved document chunks are passed as context to the Groq-hosted LLM.

The generation prompt instructs the model to:

- Answer using only the retrieved context.
- Avoid inventing information.
- Identify missing information.
- Provide source citations.

## Metadata Filtering

Users can restrict retrieval to a selected organization or search across all available documents.

## Security

- API credentials are stored in environment variables.
- The `.env` file should not be committed to GitHub.
- Virtual environment and generated database files should be excluded from version control.

## Author

Developed as an academic practical implementation of an Enterprise Hybrid Retrieval-Augmented Generation system.
