# 📄 AI Document Intelligence Platform (RAG-Based)

An end-to-end **AI-powered document intelligence system** that ingests PDFs, extracts structured data, builds semantic embeddings, and enables **deal-specific & multi-document semantic search** with **exportable AI answers** (PDF / DOCX).

Built with **FastAPI, PostgreSQL, OpenAI embeddings, OCR, and RAG**.

---

## 🚀 Features

### ✅ Document Ingestion
- PDF upload & storage
- OCR-based text extraction (Tesseract + Poppler)
- Page-aware text extraction

### ✅ Metadata Extraction
- AI-powered metadata parsing:
  - Title
  - Sector
  - Announcement date
  - Maturity date
  - Currency
  - Issue size

### ✅ Sectioning & Chunking
- Logical section extraction using LLM
- Page-range tracking (page_start → page_end)
- Chunking for long sections
- Embedding generation for each chunk

### ✅ Semantic Search (RAG)
- Global multi-document search
- Deal-specific search via `deal_id`
- Cosine similarity ranking
- AI-generated answers grounded in document content

### ✅ Citations
- Source sections returned with:
  - Section ID
  - Page numbers
  - Text preview

### ✅ Export Answers
- Export AI responses as:
  - 📄 PDF
  - 📝 DOCX
- Supports **multiple Q&A in a single report**

---

## 🧱 Tech Stack

| Layer | Tech |
|-----|------|
Backend | FastAPI
Database | PostgreSQL
ORM | SQLAlchemy
AI | OpenAI (Embeddings + RAG)
OCR | Tesseract OCR
PDF Processing | pdf2image, Poppler
Vector Storage | PostgreSQL (FLOAT[] embeddings)
Exports | ReportLab (PDF), python-docx (DOCX)

---

## 📂 Project Structure

``` bash
ai-doc-intelligence/
├── api/
│ ├── main.py
│ └── routes/
│ ├── search.py
│ └── export.py
│
├── db/
│ ├── models.py
│ ├── sessions.py
│ └── crud.py
│
├── extraction/
│ ├── metadata_pipeline.py
│ ├── section_extractor.py
│ ├── run_chunking_pipeline.py
│ └── test_metadata.py
│
├── ingestion/
│ └── text_extractor.py
│
├── llm/
│ ├── embeddings.py
│ └── rag_answer.py
│
├── data/
│ └── pdfs/
│
├── .env
├── requirements.txt
└── README.md
```

``` bash


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-repo/ai-doc-intelligence.git
cd ai-doc-intelligence
```

## 2️⃣ Create Virtual Environment
``` bash
- python -m venv .venv
- source .venv/bin/activate   # Linux / Mac
- .venv\Scripts\activate      # Windows
```
## 3️⃣ Install Dependencies

``` bash
pip install -r requirements.txt

```

## 5️⃣ Environment Variables

- Create .env:

``` bash 
OPENAI_API_KEY=your_api_key_here
DATABASE_URL=postgresql://user:password@localhost:5432/doc_ai
```


## PDF → OCR → Pages → Sections → Chunks → Embeddings
                                   ↓
                             Semantic Search
                                   ↓
                            AI Answer + Citations
                                   ↓
                             Export (PDF / DOCX)



👨‍💻 Author

Built by Devansh Rajpoot
AI | Backend | RAG Systems | Document Intelligence

📜 License

MIT License


---

If you want next:
- 📌 **Frontend README**
- 📊 **Architecture diagram**
- 📄 **API reference**
- 🧪 **Testing guide**

Just tell me 👌


