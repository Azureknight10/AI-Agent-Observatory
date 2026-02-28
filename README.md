AI Agent Observatory is a mini “control room” for your agents: it logs every run, tool call, error, and token so you can see reliability, latency, and cost in one place. [stack-ai](https://www.stack-ai.com/insights/the-complete-guide-to-ai-agent-observability-and-monitoring)

```markdown
# AI Agent Observatory

A mini internal **observatory** for AI agents and LLM workflows. It captures rich telemetry for each run (inputs, outputs, tools, tokens, errors) and turns it into dashboards and insights you can use to debug, optimize, and demo your agents like a real platform team.[cite:1][web:21]

## ✨ What this is

AI Agent Observatory is a local-first observability console for LLM- and agent-based apps. It focuses on:

- End-to-end traces for each workflow run (from user request to final answer)[web:16][web:23]  
- Per-step details for tool calls, retries, and failures  
- Cost and token tracking by agent, workflow, and model[web:11][web:18]  
- Reliability and latency metrics with simple “is something wrong right now?” views[web:13][web:22]  

Think of it as an internal AI “mission control” where you can hit **Go**, stream synthetic or real traffic through your agents, and watch how they behave in real time.[cite:10][web:20]

## 🧩 Core concepts

The system is built around a few core entities:

- **Workflow** – A named scenario like `code_review_agent`, `rag_qa_agent`, `customer_support_agent`.  
- **Run** – One execution of a workflow: has `run_id`, `workflow`, `status`, `latency_ms`, `total_tokens`, `total_cost`.  
- **Step** – A single step inside a run: model call or tool call with its own latency, tokens, and outcome.[web:16][web:23]  
- **Error** – Normalized error events with `error_type`, `message`, `stack`, and `severity`.  
- **Cost** – Computed from token usage and per-model pricing, attributed to workflows and agents.[web:11][web:24]  

You can plug any agent framework into this as long as it can call a simple HTTP logging API.

## 🏗️ Architecture

High-level architecture:

- **Client agents** (your apps, CLI tools, or simulations)  
  - Call logging endpoints: `POST /runs/start`, `POST /runs/step`, `POST /runs/end`, `POST /events/error`.  
- **Ingest API** (Node/FastAPI/etc.)  
  - Validates payloads, enriches with timestamps/request IDs, and writes to the database.[web:16][web:23]  
- **Store** (SQLite/Postgres)  
  - Stores runs, steps, errors, and cost metrics for querying and dashboards.  
- **Analytics & metrics jobs**  
  - Batch or streaming jobs to compute SLO-style metrics: success rate, p95 latency, cost per 1k requests, etc.[web:16][web:25]  
- **Dashboard (tracker.html)**  
  - A web UI showing live tiles, tables, and charts for workflows, plus drilldowns into individual runs.[cite:5][web:23]  

_Inspired by LLM observability stacks that combine tracing, token metrics, and dashboards (e.g., OpenTelemetry + Grafana, Langfuse, and agent-focused tools).[web:16][web:22][web:23]_

## 🔍 Features

- **Run timeline**  
  - See a chronological view of each run: prompts, model calls, tools, and responses.[web:17][web:23]  

- **Tool and agent metrics**  
  - Track tool call counts, error rates, and token usage per tool and per agent.[web:18][web:21]  

- **Cost observability**  
  - Cost per workflow, per agent, and per model, with simple “who is burning the budget?” views.[web:11][web:24]  

- **Reliability and latency**  
  - Success/failure rates, error breakdowns, and p95 latency by workflow and model.[web:13][web:16][web:22]  

- **Traffic simulator (optional)**  
  - A small script that generates synthetic runs so you can demo live metrics moving in real time.[cite:10]  

## 🚀 Getting started

### 1. Prerequisites

- Node.js or Python runtime (depending on the backend implementation)  
- SQLite or Postgres  
- An API key for your LLM provider(s) (OpenAI/Anthropic/others)  

### 2. Clone and install

```bash
git clone https://github.com/<your-username>/ai-agent-observatory.git
cd ai-agent-observatory

# Example for a Node backend
npm install
```

### 3. Configure environment

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Set values like:

```env
DATABASE_URL=postgres://...
OBSERVATORY_PORT=4000

OPENAI_API_KEY=...
ANTHROPIC_API_KEY=... # optional
```

### 4. Run the stack

```bash
# Start backend API + metrics
npm run dev:server

# Start dashboard UI
npm run dev:client
```

Open the dashboard in your browser (e.g., `http://localhost:5173`) and you should see the observatory home view.[web:23]

### 5. Send your first events

Call the logging API from any agent or script:

```bash
curl -X POST http://localhost:4000/runs/start \
  -H "Content-Type: application/json" \
  -d '{
    "run_id": "run_123",
    "workflow": "code_review_agent",
    "user_id": "demo-user",
    "input_summary": "Review PR #42",
    "tags": ["demo","local"]
  }'
```

Then log steps and complete the run with `POST /runs/step` and `POST /runs/end`. Your dashboard tiles and tables should update within a few seconds.

## 🧪 Development status

Current v0 goals:

- [ ] Minimal logging API (runs, steps, errors)  
- [ ] SQLite/Postgres schema and migrations  
- [ ] Basic dashboard (today’s runs, error rate, cost tiles)  
- [ ] Synthetic traffic simulator script  
- [ ] Example integration snippet for a simple agent  

Future ideas:

- Alerting hooks (e.g., send a Slack/Teams message on SLO breaches).[web:13][web:22]  
- Deeper traces with span-style timing and per-token latency.[web:16][web:25]  
- Quality/eval hooks (LLM-as-judge scores, human feedback).[web:12][web:21]  

## 🧱 Project structure (example)

```text
ai-agent-observatory/
├── apps/
│   ├── api/             # Ingest + metrics API
│   └── dashboard/       # Web UI (tracker.html or SPA)
├── scripts/
│   └── traffic_sim/     # Synthetic load generator
├── db/
│   ├── schema.sql       # Runs/steps/errors tables
│   └── migrations/
├── PROJECT_TRACKER.md   # Build phases & tasks
└── README.md
```

This layout mirrors other multi-agent observability repos, with a clear separation between ingest, storage, and UI layers.[web:19][web:23]

## 🧭 Why this is useful

Teams building agents need to see not just “does it respond?” but **how** it behaves in production: which tools it calls, where it gets stuck, how much it costs, and how often it fails.[web:14][web:21][web:24] AI Agent Observatory gives you a compact but realistic slice of that, suitable for local development, demos, and portfolio projects.[cite:3][web:24]
```

If you tell me your actual tech choices (Node vs Python, DB, UI stack), I can swap in concrete commands and a real folder tree tailored to your implementation.