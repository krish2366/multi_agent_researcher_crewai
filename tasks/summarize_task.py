from crewai import Task

def build_summarize_task(agent,emit):
    return Task(
        description=(
            "Read raw research from memory_read('raw_research'). "
            "Write a clean textual summary ONLY. "
            "Do NOT save to memory using memory_write unless explicitly instructed."
        ),
        agent=agent,
        callback=lambda _: emit({
            "type": "agent_status",
            "agent": "summarizer",
            "status": "completed",
            "task": "summarize"
        }),
        expected_output="A clean summarized version of the research."
    )