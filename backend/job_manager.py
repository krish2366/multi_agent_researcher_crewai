"""
Simple in-memory job manager.
Provides per-job asyncio Queue and status store.
"""

import asyncio
from typing import Dict, Any

JOB_QUEUES: Dict[str , asyncio.Queue] = {}
JOB_STATUS: Dict[str, Dict[str, Any]] = {}

def create_job(job_id: str):
    q = asyncio.Queue()
    JOB_QUEUES[job_id] = q
    JOB_STATUS[job_id] = {"status" : "pending"}
    return q

def get_queue(job_id: str):
    return JOB_QUEUES.get(job_id)

def set_status(job_id: str, status: str, data: Any = None):
    JOB_STATUS[job_id] = {"status" : status, "data" : data}

def get_status(job_id: str):
    return JOB_STATUS.get(job_id, {"status" : "not_found"})