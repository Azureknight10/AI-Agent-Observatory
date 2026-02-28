import asyncio
import random
import time
import aiosqlite
from .db import DB_PATH
from .logger import log_run, log_step
from .test_logger import WORKFLOWS, MODELS

async def simulate_live_traffic():
    print("Starting live traffic simulator...")
    print("Press Ctrl+C to stop.")
    
    while True:
        # Pick a random workflow
        wf = random.choice(WORKFLOWS)
        
        # Simulate realistic metrics
        if wf["id"] == "WF-DEV-PR-01":
            status = random.choices(["success", "failed"], weights=[96, 4])[0]
            latency = random.randint(3000, 8000)
            tokens = random.randint(1000, 4000)
        elif wf["id"] == "WF-DOC-QA-03":
            status = random.choices(["success", "failed"], weights=[88, 12])[0]
            latency = random.randint(6000, 15000)
            tokens = random.randint(2000, 8000)
        else: # WF-ADOPT-07
            status = random.choices(["success", "failed"], weights=[91, 9])[0]
            latency = random.randint(8000, 20000)
            tokens = random.randint(3000, 10000)
            
        model = random.choice(MODELS)
        cost = tokens * model["cost_per_1k"] / 1000 
        
        run_id = await log_run(wf["id"], status, tokens, cost, latency)
        
        # log a couple steps
        await log_step(run_id, "retrieve_context", "vector_db", "success", int(tokens*0.3), cost*0.1, int(latency*0.2))
        await log_step(run_id, "generate_response", model["id"], status, int(tokens*0.7), cost*0.9, int(latency*0.8))
        
        print(f"Logged 1 run for {wf['id']}. Waiting for next event...")
        await asyncio.sleep(random.uniform(2.0, 5.0))

if __name__ == "__main__":
    try:
        asyncio.run(simulate_live_traffic())
    except KeyboardInterrupt:
        print("\nSimulator stopped.")
