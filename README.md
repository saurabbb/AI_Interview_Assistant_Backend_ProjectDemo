# DocuChat AI - Interview Assistant Backend

A FastAPI-based backend for document processing and conversational AI with interview booking capabilities.

## Features

- **Document Ingestion**: Upload and process PDF/TXT files
- **Text Chunking**: Multiple chunking strategies (fixed-size, sentence-aware)
- **Vector Storage**: Pinecone integration for semantic search
- **Conversational RAG**: Custom retrieval-augmented generation
- **Chat Memory**: Redis-based conversation history
- **Interview Booking**: Schedule interviews with candidate details

## Tech Stack

- **Framework**: FastAPI
- **Vector DB**: Pinecone 
- **Memory**: Redis
- **Database**: SQLite/PostgreSQL
- **Embeddings**: Sentence Transformers
- **File Processing**: PyPDF2

## Setup

1. **Clone and install dependencies**:
```bash
pip install -r requirements.txt