from crewai import Agent
from tools.memory_read import MemoryReadTool

def build_reporter(llm):
    return Agent(
        role="Reporter",
        goal="Write a polished markdown report based on all prior work.",
        backstory="You create clean, structured documents.",
        llm=llm,
        tools=[MemoryReadTool()],
        verbose=True
    )
