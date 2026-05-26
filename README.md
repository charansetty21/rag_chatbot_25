# rag_chatbot_25
# RAG Chatbot using LangChain, Ollama, and ChromaDB

## Overview

This project is a **Retrieval-Augmented Generation (RAG) Chatbot** built using:

* LangChain
* Ollama
* Llama 3
* Chroma

The chatbot can:

* Load PDF documents
* Split documents into chunks
* Create embeddings
* Store embeddings in a vector database
* Retrieve relevant information
* Generate intelligent answers using a local LLM

This project demonstrates the core architecture of modern AI-powered document assistants and local knowledge-based chat systems.

---

# Features

* PDF document loading
* Text chunking using LangChain
* Embedding generation
* Semantic search
* Vector database storage using ChromaDB
* Local LLM integration with Ollama
* Interactive question-answering system
* Fully offline/local execution

---

# Project Architecture

```text id="j4m8q1"
PDF Documents
      ↓
Document Loader
      ↓
Text Chunking
      ↓
Embeddings
      ↓
Chroma Vector Database
      ↓
Retriever
      ↓
Llama3 via Ollama
      ↓
Answer Generation
```

---

# Technologies Used

| Technology             | Purpose                   |
| ---------------------- | ------------------------- |
| Python                 | Core programming language |
| LangChain              | RAG pipeline framework    |
| Ollama                 | Local LLM execution       |
| Llama3                 | Large Language Model      |
| ChromaDB               | Vector database           |
| HuggingFace Embeddings | Text embeddings           |
| PyPDFLoader            | PDF processing            |

---

# Installation

## Clone Repository

```bash id="v9x2m4"
git clone https://github.com/YOUR_USERNAME/rag_chatbot_25.git
```

---

## Navigate to Project

```bash id="k6m1q8"
cd rag_chatbot_25
```

---

## Create Virtual Environment

```bash id="x3m7q2"
python3 -m venv venv
```

---

## Activate Virtual Environment

### macOS/Linux

```bash id="n5x2m8"
source venv/bin/activate
```

---

# Install Dependencies

```bash id="q8m4x1"
pip install langchain==0.1.20
pip install langchain-community
pip install langchain-text-splitters
pip install chromadb
pip install sentence-transformers
pip install pypdf
```

---

# Install Ollama

Download and install:

[Ollama Official Website](https://ollama.com?utm_source=chatgpt.com)

---

# Pull Llama3 Model

```bash id="r2m7q5"
ollama run llama3
```

---

# Running the Project

## Start Ollama

Open terminal 1:

```bash id="u7x1m4"
ollama run llama3
```

---

## Run Application

Open terminal 2:

```bash id="m4q8x2"
python3 app.py
```

---

# Example Questions

```text id="y2m7q1"
What is Artificial Intelligence?

Explain machine learning.

What are the applications of AI?
```

---

# How RAG Works

## 1. Document Loading

The PDF is loaded using:

```python id="t6x2m8"
PyPDFLoader()
```

---

## 2. Chunking

Large documents are split into smaller chunks using:

```python id="v1m9q4"
RecursiveCharacterTextSplitter()
```

---

## 3. Embeddings

Text chunks are converted into vectors using HuggingFace embeddings.

---

## 4. Vector Database

Embeddings are stored in ChromaDB for semantic retrieval.

---

## 5. Retrieval

Relevant chunks are retrieved based on similarity search.

---

## 6. Generation

Llama3 generates answers using retrieved context.

---

# Folder Structure

```text id="h8m3q1"
rag_chatbot_25/
│
├── app.py
├── data/
│   └── sample.pdf
├── db/
├── venv/
├── .gitignore
└── README.md
```

---

# Future Improvements

* Web UI using Streamlit
* Multi-PDF support
* Chat history memory
* Hybrid search
* Agentic workflows
* Cloud deployment
* API integration
* Multi-user support

---

# Learning Outcomes

This project helps understand:

* Retrieval-Augmented Generation (RAG)
* Vector databases
* Embeddings
* Semantic search
* Local LLM deployment
* LangChain workflows
* AI application architecture

---

# Author

Developed as a beginner-friendly AI engineering project for learning modern RAG systems and local AI application development.
