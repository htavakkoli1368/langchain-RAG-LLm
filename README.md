# RAG Learning Project

A hands-on project for learning and implementing **Retrieval-Augmented Generation (RAG)** using Python, LangChain, Hugging Face Embeddings, ChromaDB, and Groq.

The project demonstrates how to build a document question-answering system that retrieves relevant information from PDF documents and uses an LLM to generate context-aware answers.

## Overview

This project follows the core RAG pipeline:

1. Load PDF documents.
2. Split documents into smaller chunks.
3. Generate vector embeddings for each chunk.
4. Store embeddings and documents in ChromaDB.
5. Retrieve relevant chunks based on user questions.
6. Pass the retrieved context to an LLM.
7. Generate answers using the retrieved information.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | RAG orchestration and document processing |
| PyPDF | PDF document loading |
| Hugging Face | Local embedding generation |
| Sentence Transformers | Multilingual embedding model |
| ChromaDB | Vector database |
| Groq | LLM inference |
| LCEL | Building composable LangChain pipelines |
| python-dotenv | Environment variable management |

## Embedding Model

This project uses:

`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`

Key characteristics:

- Supports multiple languages, including English and Persian.
- Generates 384-dimensional embeddings.
- Runs locally without requiring a paid embedding API.
- Uses normalized embeddings for vector similarity search.

## Project Structure

```text
rag-learning/
│
├── data/
│   └── Hossein.pdf
│
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── search.py
│   └── rag_chain.py
│
├── chroma_db/
│
├── .env
├── .gitignore
├── requirements.txt
├── build_index.py
├── main.py
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/rag-learning.git
cd rag-learning
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 5. Add a PDF Document

Place your PDF files inside the `data/` directory.

Update the PDF path in `build_index.py` if necessary.

### 6. Build the Vector Index

```bash
python build_index.py
```

This process:

- Loads the PDF document.
- Extracts its text and metadata.
- Splits the content into chunks.
- Generates embeddings.
- Stores the resulting vectors in ChromaDB.

### 7. Run Semantic Search

```bash
python -m src.search
```

Ask questions and inspect the retrieved document chunks and similarity distances.

### 8. Run the RAG Question-Answering System

```bash
python -m src.rag_chain
```

The application retrieves relevant document chunks and uses the Groq LLM to generate answers based on the retrieved context.

## Current Features

- [x] PDF document loading
- [x] Document splitting with metadata preservation
- [x] Local multilingual embedding generation
- [x] Persistent vector storage using ChromaDB
- [x] Semantic similarity search
- [x] Retriever integration
- [x] RAG chain using LangChain Expression Language (LCEL)
- [x] LLM-based question answering with Groq

## Planned Features

- [ ] Conversational RAG and chat history
- [ ] Metadata-based filtering
- [ ] Retrieval evaluation
- [ ] Reranking retrieved documents
- [ ] LangSmith tracing and monitoring
- [ ] Qdrant integration as an alternative vector database
- [ ] Support for multiple PDF documents

## Important Notes

- The embedding model runs locally, so no paid embedding API is required.
- Groq is used for LLM inference.
- ChromaDB persists the vector index locally in the `chroma_db/` directory.
- The same embedding model and configuration must be used for both indexing and querying.
- Scanned PDFs require an OCR step before text extraction.
- Retrieval quality depends on document quality, chunking strategy, embedding model, and retrieval configuration.

## Learning Goals

The main goal of this repository is to understand the internal components of a RAG system rather than simply using a pre-built RAG implementation.

Each stage is implemented and tested separately to make the overall architecture easier to understand and extend.

## License

This project is intended for educational and experimental purposes. Add a license file if you plan to distribute or reuse the project under specific licensing terms.
