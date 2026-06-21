# IDF-BOT: Financial & Regulatory Document RAG System

A local, secure, and optimized Retrieval-Augmented Generation (RAG) system for processing financial compliance documents and reports. Developed for the NLP module at ENSIAS as part of the Digital Engineering for Finance (IDF) program.

---

## ✨ Key Features

| Feature                       | Description                                                                                                 |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------- |
| **Hybrid Document Ingestion** | Automatic text extraction from PDFs with fallback to OCR (Tesseract) for scanned pages                      |
| **Semantic Chunking**         | Intelligent phrase-based splitting with overlap preservation for financial context                          |
| **Local Vector Indexing**     | Lightweight multilingual embeddings (`paraphrase-multilingual-MiniLM-L12-v2`) with FAISS geometric indexing |
| **Deterministic Generation**  | DeepSeek API integration with context injection and zero temperature to eliminate hallucinations            |
| **Secure Web API**            | FastAPI-based architecture with rate limiting (SlowAPI) for DoS protection                                  |
| **Modern Web Interface**      | Clean, interactive UI with neo-brutalism design                                                             |

---

## 📋 Prerequisites

- **Python**: 3.10 or higher
- **Tesseract OCR**: Installed and configured with French language pack (`fra`)
  - [Download Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)

---

## 🚀 Quick Start

### 1. Setup Virtual Environment

```bash
cd Chatbot
python -m venv myenv

# Windows (PowerShell)
.\myenv\Scripts\Activate.ps1

# Windows (CMD)
.\myenv\Scripts\activate.bat

# macOS/Linux
source myenv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
uvicorn main:app --reload
```

Access the interface at `http://localhost:8000`

---

## 📁 Project Structure

```
.
├── main.py                    # FastAPI application entry point
├── pdf_reader.py             # PDF processing and text extraction
├── recherche_semantique.py   # Semantic search with FAISS indexing
├── prompt.py                 # LLM prompt management
├── requirements.txt          # Python dependencies
├── static/
│   └── index.html           # Web interface
├── pdf/                      # Input documents folder
└── myenv/                    # Virtual environment
```

---

## 🔧 Core Components

- **`main.py`**: FastAPI server with endpoints for querying and document management
- **`pdf_reader.py`**: Extracts text from PDFs with native text or OCR fallback
- **`recherche_semantique.py`**: Vector search using FAISS for semantic retrieval
- **`prompt.py`**: Manages prompt engineering for DeepSeek LLM

---

## 📖 Usage

1. **Upload Documents**: Place PDF files in the `pdf/` folder
2. **Query**: Use the web interface to ask questions about your documents
3. **Get Answers**: The system retrieves relevant context and generates accurate responses

---

## ⚙️ Configuration

Key environment variables (if needed):

- Set your DeepSeek API key for LLM integration
- Configure Tesseract path if not in system PATH

---

## 📝 Notes

- All processing is performed locally for security
- Rate limiting prevents abuse and excessive API costs
- Deterministic generation ensures reproducible results

---

## 👨‍💼 Authors

Developed at ENSIAS for the Digital Engineering for Finance program
