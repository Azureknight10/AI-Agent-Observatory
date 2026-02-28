import asyncio
import random
import aiosqlite
from .db import DB_PATH
from .logger import log_run, log_step

WORKFLOWS = [
    {"id": "WF-DEV-PR-01", "name": "DevOps PR Review Agent", "desc": "Reviews PRs for style and bugs"},
    {"id": "WF-DOC-QA-03", "name": "Document Q&A Copilot", "desc": "Answers questions based on company policies"},
    {"id": "WF-ADOPT-07", "name": "AI Adoption Reporter", "desc": "Generates weekly summaries of AI usage"}
]

MODELS = [
    {"id": "gpt-4-turbo", "name": "GPT-4 Turbo", "cost_per_1k": 0.01},
    {"id": "gpt-3.5-turbo", "name": "GPT-3.5 Turbo", "cost_per_1k": 0.0015},
    {"id": "claude-3-opus", "name": "Claude 3 Opus", "cost_per_1k": 0.015}
]

async def seed_metadata():
    async with aiosqlite.connect(DB_PATH) as db:
        for wf in WORKFLOWS:
            await db.execute("INSERT OR IGNORE INTO workflows (id, name, description) VALUES (?, ?, ?)", 
                             (wf["id"], wf["name"], wf["desc"]))
        for m in MODELS:
            await db.execute("INSERT OR IGNORE INTO models (id, name, cost_per_1k_tokens) VALUES (?, ?, ?)", 
                             (m["id"], m["name"], m["cost_per_1k"]))
        await db.commit()

async def simulate_runs():
    for wf in WORKFLOWS:
        # Simulate 20-30 runs
        num_runs = random.randint(20, 30)
        for _ in range(num_runs):
            # random metrics
            # Success biased depending on workflow to simulate the tracker.html values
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

async def main():
    print("Seeding metadata...")
    await seed_metadata()
    print("Simulating runs...")
    await simulate_runs()
    print("Done!")

if __name__ == "__main__":
    asyncio.run(main())
