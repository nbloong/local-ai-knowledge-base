# 🧠 Local AI Knowledge Base (Offline)

A fully **offline Local AI knowledge base** (0 API key required)  
Supports PDF ingestion, vector search, and local Q&A (RAG).

---

## ✨ Features
- 100% local execution
- PDF document ingestion
- FAISS vector search
- Sentence-Transformers embeddings
- Expandable loaders (OCR / Word / Excel)

---

## 📦 Tech Stack
- Python 3.10+
- FAISS (CPU)
- sentence-transformers
- PyPDF

---

## 🚀 Installation

```bash
pip install -r requirements.txt

## Usage
python ingest.py
python app.py

## Notes
Vector DB and documents are excluded via .gitignore
Bring your own PDF files

## Roadmap
 Web UI
 Chat history
 Multi-document reasoning

 > ⚠️ Vector store files are generated at runtime and are not tracked by Git.

## ⚡ Quick Start
```bash
pip install -r requirements.txt
python ingest.py
python app.py
