# 🤖 Lab 6 – Building Tool-Using AI Agents with Ollama

## 📌 Project Overview

This project was developed for **PUSL 3205 – Large Language Models and Generative AI**.

The project demonstrates how to build AI agents using **Ollama, LangChain, and local Large Language Models (LLMs)**. The agents can use different tools to perform tasks such as calculations, retrieving system information, searching files, remembering user information, and retrieving information from university documents using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

### 🧮 1. Calculator Agent

The Calculator Agent uses an AI model to understand mathematical requests and automatically performs calculations using the Windows Calculator.

**File:**

```text
calculator_agent.py
```

Example:

```text
Calculate 25 times 4
```

---

### 🛠️ 2. Multi-Tool AI Agent

The Multi-Tool Agent provides several tools:

- 🧮 Calculator
- 📅 Date and Time
- 📝 Notepad
- 🔍 File Search
- 📄 File Creation
- 💻 System Information

**File:**

```text
multi_tool_agent.py
```

---

### 🧠 3. AI Agent with Memory

This agent uses **SQLite** to store and retrieve user information.

Available tools:

- 🧮 Calculator Tool
- 🧠 Memory Search Tool

Example:

```text
My name is Chanu
```

The agent can later retrieve stored information.

**File:**

```text
memory_agent.py
```

---

### 📚 4. RAG-Powered AI Agent

The RAG Agent retrieves information from university PDF documents.

Technologies used:

- PyMuPDF
- LangChain
- ChromaDB
- Ollama Embeddings
- Llama 3.2

The agent:

1. Loads PDF documents.
2. Splits documents into smaller chunks.
3. Converts chunks into vector embeddings.
4. Stores embeddings in ChromaDB.
5. Retrieves relevant information based on user questions.
6. Uses the LLM to generate answers based on the retrieved context.

**File:**

```text
rag_agent.py
```

---

## 🛠️ Technologies Used

- Python 3.12
- Ollama
- Llama 3.2 (`llama3.2:3b`)
- Qwen Embedding Model (`qwen3-embedding:0.6b`)
- LangChain
- ChromaDB
- SQLite
- PyAutoGUI
- PyMuPDF

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Lab6_AI_Agents
```

### 2. Create a virtual environment

```bash
python -m venv lab6_env
```

### 3. Activate the environment

**PowerShell:**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\lab6_env\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install the Ollama models

```bash
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

---

## ▶️ Running the Agents

### Calculator Agent

```bash
python calculator_agent.py
```

### Multi-Tool Agent

```bash
python multi_tool_agent.py
```

### Memory Agent

```bash
python memory_agent.py
```

### RAG Agent

Place PDF documents inside the `data` folder, then run:

```bash
python rag_agent.py
```

---

## 📂 Project Structure

```text
Lab6_AI_Agents/
│
├── calculator_agent.py
├── multi_tool_agent.py
├── memory_agent.py
├── rag_agent.py
│
├── data/
│   └── University_Document.pdf
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🎓 Course

**PUSL 3205 – Large Language Models and Generative AI**

### Lab 6: Building a Tool-Using AI Agent with Ollama

This project covers calculator tools, multiple AI agent tools, agent memory using SQLite, and RAG-powered information retrieval, following the Lab 6 activities.