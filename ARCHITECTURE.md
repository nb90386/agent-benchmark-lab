# Agent Benchmark Lab — Architecture

## Overview
Single-page web application for benchmarking AI agents on structured evaluation tasks.

## Stack
- **Runtime**: Python 3.13 + FastAPI
- **ORM**: SQLAlchemy 2.0 + SQLite
- **Frontend**: Vanilla JS + Canvas API (zero dependencies)
- **Testing**: pytest + FastAPI TestClient
- **CI**: GitHub Actions

## Directory Structure
```
agent-benchmark-lab/
├── app/
│   ├── main.py          # FastAPI application, all API routes
│   └── index.html       # Complete single-page frontend
├── lib/
│   ├── database.py      # SQLAlchemy models (Benchmark, Task, Run, Score)
│   └── models.py        # Pydantic request/response schemas
├── tests/
│   └── test_api.py      # 9 API tests
├── scripts/
│   └── seed.py          # Demo data seeder
├── .github/workflows/
│   └── ci.yml           # GitHub Actions CI
├── PROJECT_PLAN.md
├── ARCHITECTURE.md
└── README.md
```

## Data Flow
1. User creates benchmark with rubric (criteria + weights)
2. User adds tasks (prompts) to benchmark
3. User runs benchmark → system executes agents against tasks
4. System scores outputs against rubric criteria
5. Results displayed as comparison charts + table
6. Results exportable as CSV/JSON

## API Design
RESTful API with JSON responses:
- Benchmarks: CRUD operations
- Tasks: Create, list per benchmark
- Runs: Create (agent execution results)
- Scores: Create (evaluation scores per criterion)
- Results: Read (aggregated comparison data)

## Frontend Architecture
Single HTML file containing:
- All CSS (design system with CSS variables)
- All JS (API client, rendering, canvas particles)
- All HTML (components rendered via JS)

No build step required. FastAPI serves the HTML directly.
