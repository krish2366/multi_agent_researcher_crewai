from crewai.tools import BaseTool
from memory.shared_memory import save_shared_memory

class MemoryWriteTool(BaseTool):
    name:str = "memory_write"
    description: str = (
        "Write a simple key-value pair to shared memory. "
        "The ONLY allowed input format is: {\"key\": \"name\", \"value\": \"text\"}. "
        "Do NOT include any other fields. Do NOT pass lists. Do NOT pass objects."
    )

    def _run(self, key: str, value:str):
        save_shared_memory(key, value)
        return f"Memory updated for key: {key}"