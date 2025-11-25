"""
Utilities for emitting events into the asyncio queue and helpers for SSE/WebSocket formatting.
"""

import asyncio
import json
from typing import Dict, Any 

def make_emit_fn(job_id: str, queue: asyncio.Queue):
    loop = asyncio.get_event_loop()
    
    def emit(event: Dict[str, Any]):
        event = dict(event)
        event.setdefault("job_id", job_id)
        try:
            loop.call_soon_threadsafe(queue.put_nowait, event)
        except Exception:
            pass
        
    return emit

async def sse_event_generator(queue: asyncio.Queue):
    """Yield Server Sent Events(SSE) formatted events from queue until a 'done' event appears."""
    
    while True:
        ev = await queue.get()
        try: 
            payload = json.dumps(ev , default = str)
        except Exception:
            payload = json.dumps({"type" : "error" , "message" : "serialization error"})
        yield f"data: {payload}\n\n"
        
        if ev.get("type") == "done":
            break