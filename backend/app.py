import asyncio 
import json
import uuid
from typing import Dict, Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

from .job_manager import create_job, get_queue, set_status, get_status
from .runners import run_crew_job
from .events import sse_event_generator

app = FastAPI(title="Multi-Agent Research Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'],
    allow_credentials = True,
    allow_methods = ['*'],
    allow_headers = ['*'],
)

@app.post("/run-research")
async def run_search(request : Request):
    payload = await request.json()
    topic = payload.get("topic","No topic provided")

    job_id = str(uuid.uuid4())
    queue = create_job(job_id)
    set_status(job_id, "pending")
    
    asyncio.create_task(run_crew_job(job_id , topic , queue))
    
    return JSONResponse({"job_id": job_id , "ws" : f"/ws/{job_id}", "sse": f"/events/{job_id}"})
    

@app.get("/events/{job_id}")
async def sse_events(job_id: str):
    queue = get_queue(job_id)
    if queue is None:
        return JSONResponse({"status": "not_found"}, status_code=404)

    return StreamingResponse(sse_event_generator(queue), media_type="text/event-stream")


@app.get("/status/{job_id}")
async def status(job_id: str):
    return JSONResponse(get_status(job_id))


from websockets.exceptions import ConnectionClosedOK, ConnectionClosedError
from starlette.websockets import WebSocketDisconnect

@app.websocket("/ws/{job_id}")
async def websocket_endpoint(websocket: WebSocket, job_id: str):
    await websocket.accept()
    queue = get_queue(job_id)
    if queue is None:
        await websocket.send_json({"type": "error", "message": "Job not found"})
        await websocket.close()
        return

    try:
        while True:
            event = await queue.get()
            # debug print (remove in production)
            print("WS SEND EVENT:", event)
            try:
                await websocket.send_json(event)
            except (WebSocketDisconnect, ConnectionClosedOK, ConnectionClosedError):
                # client disconnected; stop sending and exit loop
                print("Client disconnected while sending event, stopping WS loop.")
                break
            except RuntimeError as e:
                # starlette may raise RuntimeError if a close message was already sent
                print("RuntimeError while sending websocket message:", e)
                break

            # If server says done, break out gracefully (client will probably close)
            if event.get("type") == "done":
                print("Received 'done' event, closing ws loop.")
                break

    except Exception as e:
        # Unexpected server-side exception: try to inform client (best-effort)
        try:
            await websocket.send_json({"type": "error", "message": str(e)})
        except Exception:
            pass
    finally:
        # try to close gracefully, but don't raise if already closed
        try:
            await websocket.close()
        except Exception:
            pass
