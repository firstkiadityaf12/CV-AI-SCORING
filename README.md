# 🚀 AI-Driven CV & Project Report Evaluation System

## Low-Latency, Resilient Evaluation Pipeline (Django, Celery, Groq LLM)

[![GitHub License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-Django%20REST-green)](https://www.djangoproject.com/)
[![LLM Provider](https://img.shields.io/badge/LLM-Groq-orange)](https://groq.com/)

This project is an **asynchronous, decoupled microservice** designed to evaluate candidate documents (CVs and Project Reports) in near real-time. It uses a structured, AI-powered scoring system, focusing heavily on **system resilience** against network latency, large payload limits, and external API failures.

---

## 🛠️ 1. Technical Stack

| Component | Role | Engineering Highlight |
| :--- | :--- | :--- |
| **Backend Framework** | Django / DRF | API Layer, Authentication, Data Validation |
| **Asynchronous Core** | Celery (Eager Mode) | Offloads heavy LLM calls to background worker, ensuring **quick HTTP responses (202 Accepted)**. |
| **LLM Provider** | Groq (Llama 3.1) | Chosen for **Low-Latency** output and reliable JSON generation. |
| **Database** | PostgreSQL | Stores `Document` files and manages `Job` lifecycle status (`queued`, `processing`, `failed`). |
| **Resilience / File I/O** | `pdfminer.six` | Efficient text extraction from PDF files. |
| **Quality Improvement** | ChromaDB (Planned) | Vector store for future **RAG implementation** to improve scoring precision with domain knowledge. |

---

## 🏁 2. Getting Started (Local Setup)

### 2.1 Prerequisites

* Python 3.10+
* Git
* A **Groq API Key** (Get one from the Groq console).

### 2.2 Installation

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/firstkiadityaf12/CV-AI-SCORING.git](https://github.com/firstkiadityaf12/CV-AI-SCORING.git)
    cd CV-AI-SCORING
    ```

2.  **Create and Activate Virtual Environment:**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    
    # For Linux/macOS
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: Ensure you generate a `requirements.txt` file from your venv: `pip freeze > requirements.txt`)*

### 2.3 Configuration

1.  **Create `.env` file:** Create a file named **`.env`** in the root directory to store sensitive credentials.

2.  **Add API Key:** Insert your Groq API Key:
    ```
    # .env
    GROQ_API_KEY="YOUR_GROQ_API_KEY_HERE"
    SECRET_KEY="YOUR_DJANGO_SECRET_KEY"
    ```

3.  **Database Setup:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

### 2.4 Running the Server

For local development, Celery is configured in **Eager Mode** to simplify testing (the worker runs instantly within the Django thread).

```bash
python manage.py runserver
