import asyncio
from .metrics import get_workflow_summary

async def run_quality_checks():
    print("Running Data Quality Rules...")
    summaries = await get_workflow_summary()
    issues_found = 0
    
    for w in summaries:
        if w['success_rate'] < 85:
            print(f"[RULES-FAIL] Workflow {w['workflow_id']} has success rate < 85% ({w['success_rate']}%)")
            issues_found += 1
        
        if w['avg_cost'] > 0.035:
            print(f"[RULES-FAIL] Workflow {w['workflow_id']} has cost outlier. Max allowed $0.035, found ${w['avg_cost']}")
            issues_found += 1
            
        # Simulate checking timeout limits or something similar
        if w['avg_latency'] > 15.0:
            print(f"[RULES-FAIL] Workflow {w['workflow_id']} has high latency. Max allowed 15s, found {w['avg_latency']}s")
            issues_found += 1
            
    if issues_found == 0:
        print("[RULES-PASS] All workflows pass baseline data quality checks.")
        return True
    
    print(f"Total Rules Failed: {issues_found}")
    return False

if __name__ == "__main__":
    asyncio.run(run_quality_checks())
