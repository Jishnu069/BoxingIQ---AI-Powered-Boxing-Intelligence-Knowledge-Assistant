# 🥊 BoxingIQ: AI-Powered Boxing Intelligence & Knowledge Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application that helps users understand and explore the **USA Boxing National Rulebook** through natural-language questions.

BoxingIQ combines Large Language Models (LLMs), semantic search, vector databases, and document retrieval to provide context-aware answers with relevant rulebook page references.

---

## 🚀 Project Overview

Understanding lengthy sports rulebooks can be challenging, especially when users need quick answers about competition regulations, equipment requirements, and official rules.

**BoxingIQ** addresses this problem by transforming the USA Boxing National Rulebook into an intelligent knowledge base.

Users can ask questions in natural language, and the system retrieves relevant sections from the rulebook before generating answers using Google's Gemini AI.

The application is designed to provide understandable, document-grounded answers rather than relying entirely on the language model's general knowledge.

---

## ✨ Key Features

- **AI-Powered Question Answering:** Ask questions about USA Boxing rules using natural language.
- **Retrieval-Augmented Generation (RAG):** Combines semantic document retrieval with Gemini AI.
- **PDF Document Processing:** Extracts text and metadata from the USA Boxing National Rulebook.
- **Intelligent Text Chunking:** Splits extracted content into smaller, overlapping chunks for effective retrieval.
- **Semantic Search:** Retrieves relevant rulebook sections using Gemini embeddings.
- **Vector Database:** Stores and searches document embeddings using ChromaDB.
- **Source References:** Provides relevant rulebook page numbers and document references.
- **Interactive Chat Interface:** User-friendly chatbot developed with Streamlit.
- **REST API:** FastAPI backend for processing user questions and returning answers.
- **Context-Grounded Responses:** Instructs the LLM to answer using retrieved rulebook content and avoid unsupported claims.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| Embedding Model | Gemini Embedding 001 |
| RAG Framework | LangChain |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Communication | REST API, Requests |
| Data Validation | Pydantic |
| Environment Management | Python Virtual Environment, python-dotenv |

---

## 🏗️ System Architecture

```text
                USER
                  |
                  v
          Streamlit Frontend
             (Chat UI)
                  |
                  v
            FastAPI Backend
                  |
                  v
             RAG Pipeline
                  |
          +-------+-------+
          |               |
          v               v
    User Question     ChromaDB
          |           Vector Search
          v               ^
    Gemini Embedding      |
          |               |
          +-------+-------+
                  |
                  v
        Retrieve Relevant
         Rulebook Sections
                  |
                  v
          Retrieved Context
                  |
                  v
           Gemini LLM
          Answer Generation
                  |
                  v
        Answer + Page References
                  |
                  v
          Streamlit Frontend
                  |
                  v
                 USER
```

### RAG Workflow

1. **Document Loading:** Extracts text from the USA Boxing National Rulebook PDF.
2. **Text Splitting:** Divides the extracted content into manageable chunks using Recursive Character Text Splitting.
3. **Embedding Generation:** Converts document chunks into numerical vectors using Gemini Embedding 001.
4. **Vector Storage:** Stores embeddings, document content, and metadata in ChromaDB.
5. **Question Processing:** Converts the user's question into an embedding.
6. **Semantic Retrieval:** Searches ChromaDB for the most relevant document sections.
7. **Answer Generation:** Sends the retrieved context and user question to Gemini.
8. **Response Delivery:** Returns the generated answer along with relevant source page references.

---

## 📂 Project Structure

```text
BoxingIQ/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── data/
│   └── documents/
│       └── USA_Boxing_Rulebook.pdf
│
├── Document_loader/
│   ├── __init__.py
│   ├── pdfloader.py
│   ├── csv_loader.py
│   └── txt_loader.py
│
├── evaluation/
│   ├── evaluate_rag.py
│   └── test_questions.csv
│
├── frontend/
│   └── app.py
│
├── services/
│   ├── __init__.py
│   ├── document_processor.py
│   └── vector_manager.py
│
├── VectorStore/
│   ├── __init__.py
│   ├── Chromadb.py
│   ├── FAISS.py
│   └── combined_vectorstore.py
│
├── embeddings.py
├── rag.py
├── rag_static.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Jishnu069/BoxingIQ---AI-Powered-Boxing-Intelligence-Knowledge-Assistant.git
```

Navigate into the project directory:

```bash
cd BoxingIQ---AI-Powered-Boxing-Intelligence-Knowledge-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project's root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

Obtain an API key through Google AI Studio:

https://aistudio.google.com/apikey

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 5. Prepare the Vector Database

BoxingIQ uses ChromaDB to store document embeddings.

Before starting the application for the first time:

- Process the USA Boxing Rulebook PDF.
- Split the extracted document into chunks.
- Generate embeddings using Gemini.
- Store the document chunks and embeddings in ChromaDB.

The application expects the ChromaDB collection to be populated before the RAG pipeline starts. The generated vector database is stored locally and is not included in the repository.

---

## ▶️ Running the Application

BoxingIQ uses FastAPI as its backend and Streamlit as its frontend.

You need two terminal windows with the virtual environment activated.

### Terminal 1: Start FastAPI Backend

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### Terminal 2: Start Streamlit Frontend

```bash
streamlit run frontend/app.py
```

The Streamlit application will open in your browser.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message and API status |
| GET | `/health` | Checks backend and RAG pipeline health |
| POST | `/ask` | Accepts a question and returns an AI-generated answer with source references |

### Example API Request

**Endpoint:**

```text
POST /ask
```

**Request Body:**

```json
{
    "question": "What equipment must a boxer wear?"
}
```

**Response Structure:**

```json
{
    "question": "What equipment must a boxer wear?",
    "answer": "The answer generated from the relevant USA Boxing Rulebook sections.",
    "sources": [
        {
            "page": 37,
            "source": "USA_Boxing_Rulebook.pdf",
            "distance": 0.24
        }
    ]
}
```

The answer and source references are generated dynamically based on the retrieved document context.

---

## 💡 Example Questions

Users can ask questions such as:

- What equipment must a boxer wear?
- What are the rules regarding mouthpieces?
- Are beards permitted during competition?
- What are the requirements for hand wraps?
- What are the rules regarding boxing uniforms?
- What happens if a boxer loses their mouthpiece during a bout?

---

## 🎯 Project Objectives

- Develop an intelligent document-based question-answering system.
- Explore practical applications of Retrieval-Augmented Generation.
- Implement semantic search using vector embeddings.
- Integrate Large Language Models with external knowledge sources.
- Build a complete AI application with a REST API and interactive frontend.
- Improve access to official boxing competition regulations.

---

## 🔮 Future Enhancements

- Support multiple boxing rulebooks and documents.
- Add conversation memory for contextual follow-up questions.
- Improve retrieval accuracy through hybrid search and reranking.
- Implement advanced RAG evaluation metrics.
- Add document upload functionality.
- Deploy the application to a cloud platform.
- Improve the chatbot interface with additional interactive features.

---

## ⚠️ Disclaimer

BoxingIQ is an educational knowledge assistant built around the USA Boxing National Rulebook revised January 1, 2026.

Its responses are generated using retrieved document content and AI models. Users should always consult the official rulebook and relevant USA Boxing authorities for authoritative interpretations.

This project is not an official USA Boxing application and is not affiliated with or endorsed by USA Boxing.

---

## 👨‍💻 Author

**Jishnu SJ**

B.Tech – Artificial Intelligence and Data Science

GitHub: [@Jishnu069](https://github.com/Jishnu069)

---

⭐ If you find this project interesting, consider giving the repository a star!
