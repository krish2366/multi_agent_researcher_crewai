from crewai import Task

def build_report_task(agent,emit):
    return Task(
        description=(
            "Write a final detailed markdown report using the summarized content. "
            "Use memory_read('raw_research') if needed."
        ),
        agent=agent,
        callback=lambda _: emit({
            "type": "agent_status",
            "agent": "reporter",
            "status": "completed",
            "task": "report"
        }),
        expected_output="A professional markdown research report."
    )
