import uuid
import json
from datetime import datetime, timezone
import aiosqlite
from .db import DB_PATH

async def log_run(workflow_id: str, status: str, total_tokens: int, total_cost: float, latency_ms: int):
    run_id = f"run_{uuid.uuid4().hex[:12]}"
    timestamp = datetime.now(timezone.utc).isoformat()
    
    # JSON log format
    log_entry = {
        "event": "run_end",
        "run_id": run_id,
        "workflow_id": workflow_id,
        "status": status,
        "total_tokens": total_tokens,
        "total_cost": total_cost,
        "latency_ms": latency_ms,
        "timestamp": timestamp
    }
    print(json.dumps(log_entry))
    
    # Insert into DB
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            INSERT INTO runs (id, workflow_id, status, total_tokens, total_cost, latency_ms, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (run_id, workflow_id, status, total_tokens, total_cost, latency_ms, timestamp))
        await db.commit()
    return run_id

async def log_step(run_id: str, step_name: str, tool: str, status: str, tokens: int, cost: float, latency_ms: int):
    step_id = f"step_{uuid.uuid4().hex[:12]}"
    timestamp = datetime.now(timezone.utc).isoformat()
    
    log_entry = {
        "event": "step_end",
        "step_id": step_id,
        "run_id": run_id,
        "step_name": step_name,
        "tool": tool,
        "status": status,
        "tokens": tokens,
        "cost": cost,
        "latency_ms": latency_ms,
        "timestamp": timestamp
    }
    print(json.dumps(log_entry))
    
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            INSERT INTO steps (id, run_id, event, step_name, tool, status, tokens, cost, latency_ms, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (step_id, run_id, 'step_end', step_name, tool, status, tokens, cost, latency_ms, timestamp))
        await db.commit()
    return step_id
