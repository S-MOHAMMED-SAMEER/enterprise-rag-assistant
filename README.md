# 🤖 Enterprise GenAI Assistant

An Enterprise Retrieval-Augmented Generation (RAG) Assistant that allows users to upload PDF documents and ask natural language questions about their content.

The system processes PDFs, generates embeddings, stores them in a vector database, retrieves relevant context, and uses a Large Language Model (LLM) to generate accurate answers.

---

## 🚀 Features

### Authentication
- User Signup
- User Login
- Password Hashing
- JWT Authentication

### PDF Processing
- Upload PDF Documents
- Extract Text from PDFs
- Automatic Text Chunking
- Embedding Generation

### Retrieval Augmented Generation (RAG)
- Vector Search using ChromaDB
- Semantic Retrieval
- Context-Aware Question Answering
- LLM-Powered Responses

### Chat Interface
- Interactive Chat UI
- Chat History
- Document-Specific Conversations
- Modern Enterprise UI

---

## 🏗️ System Architecture

PDF Upload
↓
Text Extraction
↓
Text Chunking
↓
Embedding Generation
↓
ChromaDB Vector Storage
↓
Similarity Search
↓
Context Retrieval
↓
LLM Response Generation
↓
User Answer

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- FastAPI

### Database
- SQLite

### Vector Database
- ChromaDB

### Embeddings
- Sentence Transformers
- all-MiniLM-L6-v2

### LLM
- Ollama
- Phi-3 Mini

### Authentication
- JWT
- Passlib

---

## 📂 Project Structure

```text
enterprise-rag-assistant/
│
├── backend/
│   ├── main.py
│   ├── auth.py
│   ├── chatbot.py
│   ├── chunker.py
│   ├── database.py
│   ├── embeddings.py
│   ├── models.py
│   ├── pdf_reader.py
│   └── vector_store.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/enterprise-rag-assistant.git

cd enterprise-rag-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Run Ollama

Install Ollama:

https://ollama.com

Pull Phi-3 Mini:

```bash
ollama pull phi3:mini
```

Start Ollama:

```bash
ollama serve
```

---

## 🚀 Run Backend

```bash
cd backend

uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

---

## 🚀 Run Frontend

Open a new terminal:

```bash
cd frontend

streamlit run app.py
```

Frontend:

```text
http://localhost:8501
```

---

## 📸 Screenshots

### Login Page

![Login](screenshots/login.png)

### Signup Page

![Signup](screenshots/signup.png)

### PDF Upload

![Upload](screenshots/upload.png)

### Question Answering

![Question Answering](screenshots/qa.png)

### Project Extraction

![Projects](screenshots/projects.png)


## 🎯 Future Improvements

- Multi-PDF Support
- Conversation Memory
- Research Assistant Mode
- Document Summarization
- Citation Generation
- Source Highlighting
- Cloud Deployment
- Role-Based Access Control

---

## 👨‍💻 Author

Syed Mohammed Sameer

B.Tech Computer Science (Data Science)

R.V.R. & J.C. College of Engineering

Oracle Cloud Infrastructure Generative AI Certified
