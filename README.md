# 🚀 AI Agent with RAG, Guardrails & RAGAS Evaluation

An end-to-end **AI Agent system** built using LangChain that combines **Retrieval-Augmented Generation (RAG)**, **safety guardrails**, and **evaluation using RAGAS**.
The project also includes a simple interactive UI powered by Gradio.

---

## 🧠 Overview

This project demonstrates how to build a **production-style AI agent pipeline**:

* 🔀 Intelligent query routing (multi-tool agent)
* 📚 RAG-based knowledge retrieval using FAISS
* 🛡️ Input/output safety guardrails
* 📊 Quantitative evaluation using RAGAS
* 🌐 Interactive web interface for user queries

---

## ⚙️ Tech Stack

* **LLM**: Groq (LLaMA 3)
* **Framework**: LangChain
* **Vector Database**: FAISS
* **Embeddings**: HuggingFace (`bge-small-en`)
* **Evaluation**: RAGAS
* **Frontend/UI**: Gradio

---

## 🔑 Features

### 1. 🔀 Multi-Tool Agent Routing

The agent decides how to handle a query:

* 🧮 Math → Calculator tool
* 📖 Knowledge queries → RAG + LLM
* 💬 General queries → Direct LLM response

---

### 2. 📚 Retrieval-Augmented Generation (RAG)

* Documents are split into chunks
* Converted into embeddings
* Stored in FAISS vector store
* Relevant context retrieved per query

---

### 3. 🛡️ Guardrails

Ensures safe usage by:

* Blocking unsafe user inputs (e.g., hacking, illegal actions)
* Filtering unsafe model outputs

---

### 4. 📊 RAGAS Evaluation

Evaluates system performance using:

* **Faithfulness** → Is answer grounded in context?
* **Correctness** → Is answer accurate vs ground truth?

---

### 5. 🌐 Interactive UI

* Built with Gradio
* Simple chat interface
* Real-time responses

---

## 🧩 Architecture

```text
User Query
   ↓
Agent Router
   ↓
 ┌───────────────┬───────────────┬───────────────┐
 │ Calculator    │ RAG Retrieval │ LLM Direct    │
 └───────────────┴───────────────┴───────────────┘
   ↓
Raw Response
   ↓
Guardrails
   ↓
Final Response
   ↓
Gradio UI

+ Separate: RAGAS Evaluation Pipeline
```

---

## 📁 Project Structure

```text
ai-agent-project/
│── app.py                              # Gradio UI
│── ai_agent_with_guardrails_ragas.py   # Core agent logic
│── test_ragas.py                       # Evaluation script
│── requirements.txt
```

---

## 🛠️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd ai-agent-project
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Set your Groq API key:

```bash
export GROQ_API_KEY=your_api_key   # Linux/Mac
set GROQ_API_KEY=your_api_key      # Windows
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open in browser:

```text
http://127.0.0.1:7860
```

---

## 🧪 Run RAGAS Evaluation

```bash
python test_ragas.py
```

---

## 📌 Example Queries

* What is RAG?
* Define LangChain
* What is Groq?
* 25 * 4

---

## 🎯 Key Learnings

* Building modular AI systems using LangChain
* Implementing RAG pipelines with vector databases
* Adding safety guardrails for responsible AI
* Evaluating LLM outputs using RAGAS
* Deploying AI apps with Gradio

---

## 🚀 Future Improvements

* Add conversation memory
* Replace rule-based routing with LLM-based agents
* Store real user queries for evaluation
* Deploy on Hugging Face Spaces
* Add real-time evaluation dashboard

---

## 📄 License

This project is open-source and available under the MIT License.

---

## ⭐ Acknowledgements

* LangChain
* RAGAS
* Gradio
* Groq

---

## 💡 Resume One-Liner

> Built an AI agent using LangChain with RAG, guardrails, and RAGAS-based evaluation, featuring multi-tool routing and deployed via a Gradio interface.
