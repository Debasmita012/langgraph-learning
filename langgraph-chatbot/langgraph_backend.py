import os

from langgraph.graph import StateGraph, START, END
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph.message import add_messages
from dotenv import load_dotenv, find_dotenv
from typing import TypedDict, Annotated
from langgraph.checkpoint.memory import MemorySaver
from pathlib import Path
from dotenv import load_dotenv





load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

if api_key:
    print("API key loaded successfully!")
else:
    print("API key not found. Check your .env contents.")

   
# Initialize LLM
llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0,
    api_key=api_key
)

   


class ChatState(TypedDict):
    messages:Annotated[list[BaseMessage],add_messages]

def chat_node(state: ChatState):
            response = llm.invoke(state["messages"])
            return {"messages": [response]}

checkpointer=MemorySaver()
graph=StateGraph(ChatState)

graph.add_node('chat_node',chat_node)

graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot=graph.compile(checkpointer=checkpointer)
    
    