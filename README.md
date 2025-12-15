# 🧠 AI Research Agent (LangGraph + RAG)

A Full-Stack Agentic AI application that intelligently routes user queries between a local knowledge base (RAG) and the live web. Built to demonstrate advanced LLM orchestration.

![Project Status](https://img.shields.io/badge/Status-Complete-success)
![Tech Stack](https://img.shields.io/badge/Stack-FastAPI%20|%20React%20|%20LangGraph-blue)

## 🚀 Features
- **Agentic Routing:** Automatically decides whether to use internal documents or search the web based on user intent.
- **RAG Pipeline:** Ingests PDF technical documents, chunks them, and stores embeddings in ChromaDB for precise retrieval.
- **Live Web Search:** Integrated with Tavily API to fetch real-time data (stocks, news, weather) when the PDF falls short.
- **Full-Stack Architecture:**
  - **Backend:** FastAPI (Python) serving asynchronous endpoints.
  - **Frontend:** React + Vite providing a responsive chat interface.
  - **Brain:** Llama-3 (via Groq) orchestrated by LangGraph.

## 🛠️ Tech Stack
| Component | Technology |
|-----------|------------|
| **Orchestration** | LangGraph, LangChain |
| **LLM Inference** | Groq (Llama-3-70b) |
| **Backend** | Python, FastAPI |
| **Frontend** | React.js, Vite, Axios |
| **Database** | ChromaDB (Vector Store) |
| **Embeddings** | HuggingFace (Local) |
| **Tools** | Tavily Search API |

## 📸 How it Works
1. **User asks a question** via the React Frontend.
2. **LangGraph Agent** analyzes the query:
   - *Is it about the uploaded PDF?* -> Call **Retriever Tool**.
   - *Is it about current events?* -> Call **Search Tool**.
3. **LLM** synthesizes the data and sends a natural language response back.

## 💻 Installation
1. Clone the repo:
   ```bash
   git clone [https://github.com/yourusername/ai-researcher-agent.git](https://github.com/yourusername/ai-researcher-agent.git)

2. Setup Backend:
   ```bash
   cd ai-researcher-agent
    python -m venv venv
    # Windows: venv\Scripts\activate
    pip install -r requirements.txt

3. Setup Frontend:
   ```bash
   cd frontend
    npm install

4. Run:
   ```
   Backend: python main.py
   Frontend: npm run dev
   
## 📄 License
  This project is open-source and available under the MIT License.
