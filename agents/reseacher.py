from crewai import Agent
from tools.web_search import WebSearchTool
from tools.memory_write import MemoryWriteTool
from tools.memory_read import MemoryReadTool

def build_researcher(llm):
    return Agent(
        role = "Researcher",
        goal = "Gather up-to-date, accurate information on the topic",
        backstory = "You are an expert at searching and extracting relevant facts.",
        tools = [WebSearchTool() , MemoryWriteTool(), MemoryReadTool()],
        llm = llm,
        verbose=True
    ) 