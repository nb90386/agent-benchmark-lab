# Agent Benchmark Lab

A web app for running and comparing AI agents on structured evaluation tasks with custom scoring rubrics, performance visualization, and exportable reports.

## Features

- **Create Benchmarks** — Define evaluation tasks with custom scoring rubrics
- **Run Agents** — Execute multiple AI agents against the same tasks
- **Score Outputs** — Evaluate results with weighted criteria
- **Visualize Results** — Bar charts comparing agent performance across criteria
- **Export Data** — Download results as CSV/JSON
- **Task Templates** — Reusable evaluation templates

## Tech Stack

- **Backend**: Python + FastAPI + SQLAlchemy + SQLite
- **Frontend**: Vanilla JS + Canvas API (no framework needed)
- **Styling**: Custom CSS with glass morphism design
- **Testing**: pytest + FastAPI TestClient
- **CI**: GitHub Actions

## Quick Start

```bash
# Install dependencies
pip install fastapi uvicorn sqlalchemy pydantic python-multipart jinja2
pip install pytest httpx

# Initialize database and seed demo data
python scripts/seed.py

# Run development server
python -m uvicorn app.main:app --reload --port 3000

# Run tests
pytest tests/ -v
```

Open http://localhost:3000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/health | Health check |
| GET | /api/benchmarks | List all benchmarks |
| POST | /api/benchmarks | Create benchmark |
| GET | /api/benchmarks/{id} | Get benchmark details |
| DELETE | /api/benchmarks/{id} | Delete benchmark |
| POST | /api/tasks | Add task to benchmark |
| POST | /api/runs | Create agent run |
| POST | /api/scores | Score a run |
| GET | /api/benchmarks/{id}/results | Get all results |
| POST | /api/benchmarks/{id}/run | Run all agents (mock) |

## Architecture

```
agent-benchmark-lab/
├── app/
│   ├── main.py          # FastAPI app + routes
│   └── index.html       # Single-page frontend
├── lib/
│   ├── database.py      # SQLAlchemy models + session
│   └── models.py        # Pydantic schemas
├── tests/
│   └── test_api.py      # API tests
├── scripts/
│   └── seed.py          # Demo data seeder
├── PROJECT_PLAN.md
├── ARCHITECTURE.md
└── README.md
```

## Data Model

- **Benchmark** → name, description, rubric (JSON)
- **Task** → benchmark_id, prompt, expected_output
- **Run** → task_id, agent_name, output, duration_ms, cost_usd, status
- **Score** → run_id, criterion, score, max_score, feedback

## License

MIT
