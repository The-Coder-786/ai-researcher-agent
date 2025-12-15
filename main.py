from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # <--- NEW IMPORT
from pydantic import BaseModel
from agent_logic import agent_app
from langchain_core.messages import HumanMessage
import uvicorn

# 1. Setup the App
app = FastAPI(title="AI Research Agent")

# 2. ALLOW FRONTEND TO TALK TO BACKEND (The Fix)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (simplest for development)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (POST, GET, OPTIONS, etc.)
    allow_headers=["*"],
)

class Request(BaseModel):
    query: str

@app.post("/chat")
def chat_endpoint(request: Request):
    try:
        initial_state = {"messages": [HumanMessage(content=request.query)]}
        result = agent_app.invoke(initial_state)
        final_message = result["messages"][-1].content
        return {"response": final_message}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("Starting AI Server...")
    uvicorn.run(app, host="0.0.0.0", port=8000)


    # Starting 
    # venv\Scripts\activate
    # python main.py

    # cd frontend
    # npm run dev