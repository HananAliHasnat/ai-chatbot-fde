# AI Chatbot – FDE Learning Project

A simple AI chatbot built as part of my Forward Deployment Engineering (FDE) learning journey.

## Tech Stack

- Python
- FastAPI
- HTML, CSS, JavaScript
- Groq API
- GPT-OSS 20B

## Architecture

User → Frontend → FastAPI Backend → Groq LLM → Response

## Features

- Interactive chatbot interface
- LLM integration using Groq API
- Conversation history during a session
- REST API communication
- Environment variable configuration

## Project Structure

```text
phase-1-llm-apis/
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── llm.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key
```

5. Start the application:

```bash
python -m uvicorn backend.main:app --reload
```

6. Open http://127.0.0.1:8000

## Learning Goals

Exploring LLM APIs, backend development, frontend integration, and building practical AI applications as part of my FDE journey.