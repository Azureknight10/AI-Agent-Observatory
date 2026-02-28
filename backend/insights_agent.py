import asyncio
import uuid
import aiosqlite
from .db import DB_PATH
from .metrics import get_workflow_summary

async def generate_insights():
    summaries = await get_workflow_summary()
    insights = []
    
    for summary in summaries:
        if summary['status'] == 'Investigate':
            text = f"{summary['workflow_id']} ({summary['name']}): Failure rate is critical ({100-summary['success_rate']}%) with {summary['failures']} failures."
            rec = "Check upstream dependencies, timeout configurations, and prompt clarity."
        elif summary['status'] == 'Cost spike':
            text = f"{summary['workflow_id']} ({summary['name']}): Average cost per run is high at ${summary['avg_cost']}."
            rec = "Consider migrating to a more efficient LLM to cut costs."
        else:
            text = f"{summary['workflow_id']} ({summary['name']}): Healthy stable operation with {summary['success_rate']}% success rate."
            rec = "No immediate action required, continue monitoring."
            
        insights.append({
            "workflow_id": summary['workflow_id'],
            "insight_text": text,
            "recommendation": rec
        })
        
    async with aiosqlite.connect(DB_PATH) as db:
        for i in insights:
            await db.execute(
                "INSERT INTO insights (id, workflow_id, insight_text, recommendation) VALUES (?, ?, ?, ?)",
                (uuid.uuid4().hex, i['workflow_id'], i['insight_text'], i['recommendation'])
            )
        await db.commit()
    return insights

if __name__ == "__main__":
    asyncio.run(generate_insights())
