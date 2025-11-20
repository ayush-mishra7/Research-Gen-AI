# ResearchGen AI – Multi-Agent Autonomous Research System

ResearchGen AI is a lightweight, modular **multi-agent research automation system** powered by LLMs.  
It simulates a true research pipeline using four intelligent agents:

- 🔍 **Search Agent** – generates surface-level findings  
- 🧩 **Extraction Agent** – extracts facts, definitions, timelines  
- 🧠 **Reasoning Agent** – produces deep insights, comparisons, causal reasoning  
- 📝 **Report Agent** – creates a structured, human-readable research report  

All agents are coordinated by an **Orchestrator Agent**, exposed through a single FastAPI endpoint.

This project is designed for **portfolio demonstration, internships, and ML/AI roles**, highlighting skills in:

- Multi-agent architecture  
- LLM orchestration  
- FastAPI backend development  
- Prompt engineering  
- Clean modular code design  

---

## 🚀 Features

### ✔ Multi-Agent Architecture  
Each agent is responsible for a specific stage of the research workflow.

### ✔ End-to-End Autonomous Research  
Input a topic → the system searches, extracts, reasons, and builds a complete research report.

### ✔ FastAPI Backend  
Easy to integrate, extend, deploy, or wrap into a frontend.

### ✔ Secure API Key Handling  
Environment variables loaded through `.env`.

### ✔ Lightweight  
No heavy ML libraries. Everything runs using Groq’s ultra-fast LLaMA models.

---

## 📁 Project Structure

```
researchgen/
│── requirements.txt
│── Dockerfile
│── README.md
│── .env              # contains GROQ_API_KEY
│── app/
│    ├── main.py
│    ├── utils.py
│    ├── models.py
│    └── agents/
│         ├── search_agent.py
│         ├── extraction_agent.py
│         ├── reasoning_agent.py
│         ├── report_agent.py
│         └── orchestrator.py
```

---

## 🔧 Installation & Setup

### 1️⃣ Create a Conda environment

```bash
conda create -n researchgen python=3.10 -y
conda activate researchgen
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Add your Groq API Key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_actual_api_key_here
```

---

## ▶️ Running the API

Start the server:

```bash
uvicorn app.main:app --reload
```

Open the interactive API docs:

👉 http://127.0.0.1:8000/docs

### Example Request:

```json
{
  "topic": "Impact of Artificial Intelligence on Healthcare",
  "depth": "standard"
}
```

---

## 🐳 Running with Docker

### Build the container

```bash
docker build -t researchgen .
```

### Run with your API key

```bash
docker run -p 8000:8000 -e GROQ_API_KEY=your_actual_key researchgen
```

---

## 🧠 How the Multi-Agent System Works

### 🗂 1. Search Agent  
Generates surface-level insights & pseudo-sources.

### 📑 2. Extraction Agent  
Extracts:
- Facts  
- Definitions  
- Entities  
- Timelines  
- Arguments  

### 🧠 3. Reasoning Agent  
Produces:
- Insights  
- Comparative analysis  
- Cause–effect reasoning  
- Trend interpretation  

### 📘 4. Report Agent  
Creates a structured research report containing:
- Title  
- Executive Summary  
- Introduction  
- Key Insights  
- Comparative Analysis  
- Cause–Effect  
- Detailed Discussion  
- Conclusion  
- References  

### 🤖 5. Orchestrator  
Coordinates all agents and returns a unified result.

---

## 🎯 Ideal For

- ML Engineer / Data Scientist internships  
- Portfolio projects  
- Demonstrating LLM orchestration  
- Backend engineering experience  
- Multi-agent architecture understanding  

---

## 👤 Author

**Ayush Mishra**  
ML & GenAI Developer  
- GitHub: @ayush-mishra7  
- LinkedIn: @ayushmishra77
