from crewai import Task
from memory.shared_memory import save_shared_memory
import json

def safe_task_output(output):
    # convert output fully to safe JSON string
    try:
        if hasattr(output, "raw") and output.raw:
            return output.raw
        if hasattr(output, "result") and output.result:
            return output.result
        if hasattr(output, "json_dict") and output.json_dict:
            return json.dumps(output.json_dict, default=str)
        if hasattr(output, "pydantic") and output.pydantic:
            return output.pydantic.json()
        # fallback
        return str(output)
    except Exception as e:
        return f"ERROR extracting output: {e}"


def build_research_task(agent, topic,emit):
    
    return Task(
        description=f"Research the topic: {topic}",
        agent=agent,
        callback=lambda output: (
            emit({
                "type": "agent_status",
                "agent": "researcher",
                "status": "completed",
                "task": "research"
            }),
            save_shared_memory("raw_research", safe_task_output(output)),
        ),
        expected_output="Raw research findings from web search."
    )
