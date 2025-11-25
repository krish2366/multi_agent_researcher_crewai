from crewai.tools import BaseTool 
from memory.shared_memory import load_shared_memory

class MemoryReadTool(BaseTool):
    name: str = "memory_read"
    description: str = "Read shared memory using a key."

    def _run(self, key: str):
        memory = load_shared_memory()
        return memory.get(key, "No entry found for this key.")