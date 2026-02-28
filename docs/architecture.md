```mermaid
flowchart TD
    A[Agentic Workflows] -->|JSON Logs| B[Logger (backend/logger.py)]
    B -->|Ingest| C[(SQLite DB)]
    C -->|Aggregate| D[Metrics Engine (backend/metrics.py)]
    C -->|Analyze| E[Insights Agent (backend/insights_agent.py)]
    D --> F[FastAPI Backend (backend/api.py)]
    E -->|Write Recommendations| C
    E --> F
    F -->|JSON API| G[Dashboard (frontend/tracker.html)]
```
