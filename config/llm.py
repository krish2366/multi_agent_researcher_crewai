from langchain_groq import ChatGroq 
from dotenv import load_dotenv
import os
from crewai import LLM

load_dotenv()

def get_llm():
    return LLM(
        model="ollama/llama3.1",
        base_url="http://localhost:11434"
    )
    