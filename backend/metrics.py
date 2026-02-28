import aiosqlite
from .db import DB_PATH

async def get_kpis():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        
        cursor = await db.execute("SELECT COUNT(*) as total, SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) as successes FROM runs")
        row = await cursor.fetchone()
        total_runs = row['total'] or 0
        successes = row['successes'] or 0
        success_rate = (successes / total_runs) * 100 if total_runs > 0 else 0
        
        cursor = await db.execute("SELECT AVG(total_cost) as avg_cost FROM runs")
        row = await cursor.fetchone()
        avg_cost = row['avg_cost'] or 0
        
        cursor = await db.execute("SELECT AVG(latency_ms) as avg_latency FROM runs")
        row = await cursor.fetchone()
        avg_latency = row['avg_latency'] or 0
        
        return {
            "success_rate": round(success_rate, 2),
            "total_runs": total_runs,
            "successes": successes,
            "failures": total_runs - successes,
            "avg_cost": round(avg_cost, 4),
            "avg_latency_s": round(avg_latency / 1000, 2)
        }

async def get_workflow_summary():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        
        query = '''
            SELECT 
                w.id,
                w.name,
                COUNT(r.id) as total_runs,
                SUM(CASE WHEN r.status='success' THEN 1 ELSE 0 END) as successes,
                SUM(CASE WHEN r.status!='success' THEN 1 ELSE 0 END) as failures,
                AVG(r.total_cost) as avg_cost,
                AVG(r.latency_ms) as avg_latency
            FROM workflows w
            LEFT JOIN runs r ON w.id = r.workflow_id
            GROUP BY w.id, w.name
            ORDER BY failures DESC
        '''
        cursor = await db.execute(query)
        rows = await cursor.fetchall()
        
        summaries = []
        for r in rows:
            runs = r['total_runs'] or 0
            successes = r['successes'] or 0
            sr = (successes / runs) * 100 if runs > 0 else 0
            
            status = "Healthy"
            if sr < 90:
                status = "Investigate"
            elif r['avg_cost'] and r['avg_cost'] > 0.03:
                status = "Cost spike"
                
            summaries.append({
                "workflow_id": r['id'],
                "name": r['name'],
                "success_rate": round(sr, 1),
                "total_runs": runs,
                "failures": r['failures'] or 0,
                "avg_cost": round(r['avg_cost'] or 0, 4),
                "avg_latency": round((r['avg_latency'] or 0) / 1000, 2),
                "status": status
            })
        return summaries

async def get_model_summary():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        
        query = '''
            SELECT 
                m.id,
                m.name,
                COUNT(s.id) as total_runs,
                SUM(CASE WHEN s.status='success' THEN 1 ELSE 0 END) as successes,
                SUM(CASE WHEN s.status!='success' THEN 1 ELSE 0 END) as failures,
                AVG(s.cost) as avg_cost,
                AVG(s.latency_ms) as avg_latency,
                SUM(s.tokens) as total_tokens
            FROM models m
            LEFT JOIN steps s ON m.id = s.tool
            GROUP BY m.id, m.name
            ORDER BY total_runs DESC
        '''
        cursor = await db.execute(query)
        rows = await cursor.fetchall()
        
        summaries = []
        for r in rows:
            runs = r['total_runs'] or 0
            successes = r['successes'] or 0
            sr = (successes / runs) * 100 if runs > 0 else 0
            
            summaries.append({
                "model_id": r['id'],
                "name": r['name'],
                "success_rate": round(sr, 1),
                "total_runs": runs,
                "failures": r['failures'] or 0,
                "avg_cost": round(r['avg_cost'] or 0, 4),
                "avg_latency": round((r['avg_latency'] or 0) / 1000, 2),
                "total_tokens": r['total_tokens'] or 0
            })
        return summaries

async def get_tool_summary():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        
        query = '''
            SELECT 
                tool as name,
                COUNT(id) as total_runs,
                SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) as successes,
                SUM(CASE WHEN status!='success' THEN 1 ELSE 0 END) as failures,
                AVG(cost) as avg_cost,
                AVG(latency_ms) as avg_latency
            FROM steps
            WHERE tool NOT IN (SELECT id FROM models)
            GROUP BY tool
            ORDER BY total_runs DESC
        '''
        cursor = await db.execute(query)
        rows = await cursor.fetchall()
        
        summaries = []
        for r in rows:
            runs = r['total_runs'] or 0
            successes = r['successes'] or 0
            sr = (successes / runs) * 100 if runs > 0 else 0
            
            summaries.append({
                "name": r['name'],
                "success_rate": round(sr, 1),
                "total_runs": runs,
                "failures": r['failures'] or 0,
                "avg_cost": round(r['avg_cost'] or 0, 4),
                "avg_latency": round((r['avg_latency'] or 0) / 1000, 2)
            })
        return summaries

async def get_cost_summary():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        
        query = '''
            SELECT 
                w.id,
                w.name,
                SUM(r.total_cost) as total_cost,
                SUM(r.total_tokens) as total_tokens,
                AVG(r.total_cost) as avg_cost
            FROM workflows w
            LEFT JOIN runs r ON w.id = r.workflow_id
            GROUP BY w.id, w.name
            ORDER BY total_cost DESC
        '''
        cursor = await db.execute(query)
        rows = await cursor.fetchall()
        
        summaries = []
        for r in rows:
            summaries.append({
                "workflow_id": r['id'],
                "name": r['name'],
                "total_cost": round(r['total_cost'] or 0, 2),
                "total_tokens": r['total_tokens'] or 0,
                "avg_cost": round(r['avg_cost'] or 0, 4)
            })
        return summaries
