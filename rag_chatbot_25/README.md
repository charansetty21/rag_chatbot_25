# RAG Chatbot

Chat with documents using LangChain + Ollama, answers grounded in retrieved chunks.

## Architecture
Upload → chunk → embed (HuggingFace) → ChromaDB → retrieve → Llama 3 via Ollama → answer

## Stack
Python · LangChain · Ollama · ChromaDB · FastAPI

## Run
```bash
pip install -r requirements.txt
ollama pull llama3
python app.py
```
<!-- Sai: replace app.py with your real entry file after pushing code -->

## Evaluation
Internal testing: ~90% relevant answers, unsupported responses reduced >60%, sub-3s responses.
<!-- Sai: add exact question count when you rerun eval -->

## Limits
Local Ollama only; no auth/permissions yet; PDF quality affects answers.
