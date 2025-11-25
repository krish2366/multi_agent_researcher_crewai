"""
Runner that executes Crew jobs in a background thread and emits events into the job queue.
"""

import asyncio 
from typing import Dict, Any

from crew.crew_setup import build_research_crew
from config.llm import get_llm
from memory.shared_memory import save_shared_memory
from .events import make_emit_fn


async def run_crew_job(job_id: str, topic: str, queue: asyncio.Queue):
    emit = make_emit_fn(job_id,queue)
    emit({
        "type": "job_status",
        "status": "starting",
        "message": f"Starting job {job_id}",
        "job_id": job_id
    })

    try:
        llm = get_llm()
        crew = build_research_crew(llm, topic,emit)
        for task in crew.tasks:
            emit({
                "type": "agent_status",
                "agent": task.agent.role,
                "status": "started",
                "task": task.description
            })

        def blocking_kickoff():
            emit({
                "type": "job_status",
                "status": "running",
                "message": "Crew Kickoff called",
                "job_id": job_id
            })

            result = crew.kickoff()
            return result
        
        result = await asyncio.to_thread(blocking_kickoff)

        try:
            save_shared_memory("final_report", str(result))
        except Exception:
            pass
        
        emit({"type" : "job_status", "status" : "finished", "message" : "Job finished", "data" : str(result)})
        emit({"type" : "done"})
    except Exception as e:
        emit({"type": "job_status", "status": "error", "message": str(e)})
        emit({"type": "done"})