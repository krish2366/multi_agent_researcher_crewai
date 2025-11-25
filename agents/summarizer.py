from crewai import Agent
from tools.memory_read import MemoryReadTool
from tools.memory_write import MemoryWriteTool 

def build_summarizer(llm):
    return Agent(
        role = "Summarizer",
        goal="Summarize the collected research clearly and concisely.",
        backstory="You specialize in distilling large amounts of information.",
        llm=llm,
        tools=[MemoryReadTool(), MemoryWriteTool()],
        verbose=True
    )