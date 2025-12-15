from typing import TypedDict, Annotated
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import create_retriever_tool
from rag_engine import get_retriever
import os

# 1. Define the State (The agent's memory of the conversation)
class AgentState(TypedDict):
    messages: list

# 2. Setup Tools
# Tool A: Search the Web (for live info)
search_tool = TavilySearchResults(max_results=2)

# Tool B: Search your PDF (for specific helmet details)
retriever = get_retriever()
retriever_tool = create_retriever_tool(
    retriever,
    "helmet_pdf_search",
    "Search for specific details about helmet detection models, YOLO training logs, and project metrics."
)

tools = [search_tool, retriever_tool]

# 3. Setup the Brain (Groq LLM)
# We use Llama-3 (powerful and fast) via Groq
llm = ChatGroq(
    model="llama-3.3-70b-versatile", 
    temperature=0,
    api_key=os.environ.get("GROQ_API_KEY")
)

# Bind tools so the LLM knows it has superpowers
llm_with_tools = llm.bind_tools(tools)

# 4. Define the Nodes (The Steps)
def chatbot(state: AgentState):
    """The main brain node that decides what to do"""
    # System message to give it a personality
    system_prompt = SystemMessage(content="You are a Research Assistant. Use the helmet_pdf_search tool for technical questions about the user's project. Use the tavily_search_results_json tool for general knowledge. If you know the answer, just say it.")
    
    messages = [system_prompt] + state["messages"]
    result = llm_with_tools.invoke(messages)
    return {"messages": [result]}

# 5. Build the Graph
graph_builder = StateGraph(AgentState)

# Add nodes
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools))

# Add edges (The Flow)
graph_builder.set_entry_point("chatbot")

# Logic: If chatbot calls a tool -> go to 'tools', else -> END
def route_tools(state: AgentState):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

graph_builder.add_conditional_edges("chatbot", route_tools)
graph_builder.add_edge("tools", "chatbot") # Loop back to chatbot after using a tool

# Finalize
agent_app = graph_builder.compile()