from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import aiosqlite
from .metrics import get_kpis, get_workflow_summary, get_model_summary, get_tool_summary, get_cost_summary
from .db import DB_PATH

app = FastAPI(title="AI Agent Observatory API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/kpis")
async def api_kpis():
    return await get_kpis()

@app.get("/api/workflows")
async def api_workflows():
    return await get_workflow_summary()

@app.get("/api/models")
async def api_models():
    return await get_model_summary()

@app.get("/api/tools")
async def api_tools():
    return await get_tool_summary()

@app.get("/api/cost")
async def api_cost():
    return await get_cost_summary()

@app.get("/api/insights")
async def api_insights():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT workflow_id, insight_text, recommendation, created_at FROM insights ORDER BY created_at DESC LIMIT 50")
        rows = await cursor.fetchall()
        return [{"workflow_id": r['workflow_id'], "insight_text": r['insight_text'], "recommendation": r['recommendation'], "created_at": r['created_at']} for r in rows]

if __name__ == "__main__":
    uvicorn.run("backend.api:app", host="0.0.0.0", port=8000, reload=True)
