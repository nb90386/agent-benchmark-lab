"""Agent Benchmark Lab — Main FastAPI Application"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
import json
import os

from lib.database import get_db, init_db
from lib.database import Benchmark, Task, Run, Score

app = FastAPI(title="Agent Benchmark Lab", version="1.0.0")

# Initialize database on startup
@app.on_event("startup")
async def startup():
    init_db()

# ─── API Routes ───

class BenchmarkCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: str = ""
    rubric: dict = Field(default_factory=dict)

class TaskCreate(BaseModel):
    benchmark_id: int
    prompt: str = Field(..., min_length=1)
    expected_output: Optional[str] = None
    metadata: dict = Field(default_factory=dict)

class RunCreate(BaseModel):
    task_id: int
    agent_name: str = "gpt-4o"
    prompt: str = ""
    output: str = ""
    duration_ms: int = 0
    cost_usd: float = 0.0
    status: str = "completed"

class ScoreCreate(BaseModel):
    run_id: int
    criterion: str
    score: float = Field(..., ge=0, le=100)
    max_score: float = 100.0
    feedback: str = ""

@app.get("/api/health")
async def health():
    return {"status": "ok", "version": "1.0.0"}

# Benchmarks
@app.get("/api/benchmarks")
async def list_benchmarks():
    db = next(get_db())
    benchmarks = db.query(Benchmark).order_by(Benchmark.created_at.desc()).all()
    return [{"id": b.id, "name": b.name, "description": b.description, "rubric": json.loads(b.rubric), "created_at": b.created_at.isoformat()} for b in benchmarks]

@app.post("/api/benchmarks")
async def create_benchmark(data: BenchmarkCreate):
    db = next(get_db())
    b = Benchmark(name=data.name, description=data.description, rubric=json.dumps(data.rubric))
    db.add(b)
    db.commit()
    db.refresh(b)
    return {"id": b.id, "name": b.name}

@app.get("/api/benchmarks/{benchmark_id}")
async def get_benchmark(benchmark_id: int):
    db = next(get_db())
    b = db.query(Benchmark).filter(Benchmark.id == benchmark_id).first()
    if not b:
        raise HTTPException(404, "Benchmark not found")
    tasks = db.query(Task).filter(Task.benchmark_id == benchmark_id).all()
    return {
        "id": b.id, "name": b.name, "description": b.description,
        "rubric": json.loads(b.rubric), "created_at": b.created_at.isoformat(),
        "tasks": [{"id": t.id, "prompt": t.prompt, "expected_output": t.expected_output, "meta": json.loads(t.meta)} for t in tasks]
    }

@app.delete("/api/benchmarks/{benchmark_id}")
async def delete_benchmark(benchmark_id: int):
    db = next(get_db())
    db.query(Score).filter(Score.run_id.in_(
        db.query(Run.id).filter(Run.task_id.in_(
            db.query(Task.id).filter(Task.benchmark_id == benchmark_id)
        ))
    )).delete(synchronize_session=False)
    db.query(Run).filter(Run.task_id.in_(
        db.query(Task.id).filter(Task.benchmark_id == benchmark_id)
    )).delete(synchronize_session=False)
    db.query(Task).filter(Task.benchmark_id == benchmark_id).delete(synchronize_session=False)
    db.query(Benchmark).filter(Benchmark.id == benchmark_id).delete(synchronize_session=False)
    db.commit()
    return {"deleted": True}

# Tasks
@app.post("/api/tasks")
async def create_task(data: TaskCreate):
    db = next(get_db())
    t = Task(benchmark_id=data.benchmark_id, prompt=data.prompt, expected_output=data.expected_output, meta=json.dumps(data.metadata))
    db.add(t)
    db.commit()
    db.refresh(t)
    return {"id": t.id, "prompt": t.prompt}

# Runs
@app.post("/api/runs")
async def create_run(data: RunCreate):
    db = next(get_db())
    r = Run(task_id=data.task_id, agent_name=data.agent_name, prompt=data.prompt, output=data.output, duration_ms=data.duration_ms, cost_usd=data.cost_usd, status=data.status)
    db.add(r)
    db.commit()
    db.refresh(r)
    return {"id": r.id, "status": r.status}

@app.get("/api/benchmarks/{benchmark_id}/results")
async def get_results(benchmark_id: int):
    db = next(get_db())
    tasks = db.query(Task).filter(Task.benchmark_id == benchmark_id).all()
    results = []
    for task in tasks:
        runs = db.query(Run).filter(Run.task_id == task.id).all()
        for run in runs:
            scores = db.query(Score).filter(Score.run_id == run.id).all()
            results.append({
                "task_id": task.id, "task_prompt": task.prompt,
                "run_id": run.id, "agent_name": run.agent_name,
                "output": run.output, "duration_ms": run.duration_ms,
                "cost_usd": run.cost_usd, "status": run.status,
                "scores": [{"criterion": s.criterion, "score": s.score, "max_score": s.max_score, "feedback": s.feedback} for s in scores]
            })
    return results

# Scores
@app.post("/api/scores")
async def create_score(data: ScoreCreate):
    db = next(get_db())
    s = Score(run_id=data.run_id, criterion=data.criterion, score=data.score, max_score=data.max_score, feedback=data.feedback)
    db.add(s)
    db.commit()
    db.refresh(s)
    return {"id": s.id, "score": s.score}

# Mock run endpoint (simulates AI agent execution)
@app.post("/api/benchmarks/{benchmark_id}/run")
async def run_benchmark(benchmark_id: int):
    """Simulate running agents against all tasks in a benchmark"""
    db = next(get_db())
    tasks = db.query(Task).filter(Task.benchmark_id == benchmark_id).all()
    results = []
    for task in tasks:
        # Create mock runs for different agents
        for agent in ["gpt-4o", "claude-sonnet-4", "gemini-2-flash"]:
            import random
            output = f"Mock output from {agent} for task: {task.prompt[:50]}..."
            r = Run(task_id=task.id, agent_name=agent, prompt=task.prompt, output=output, duration_ms=random.randint(800, 3000), cost_usd=round(random.uniform(0.01, 0.05), 4), status="completed")
            db.add(r)
            db.commit()
            db.refresh(r)
            # Auto-score
            for criterion in ["accuracy", "completeness", "clarity"]:
                s = Score(run_id=r.id, criterion=criterion, score=round(random.uniform(60, 98), 1), max_score=100, feedback=f"Auto-scored {criterion}")
                db.add(s)
            db.commit()
            results.append({"run_id": r.id, "agent": agent, "output": output})
    return {"runs_created": len(results)}

# ─── Frontend ───

@app.get("/", response_class=HTMLResponse)
async def index():
    return HTMLResponse(content=open("app/index.html").read())

@app.get("/benchmark/{benchmark_id}", response_class=HTMLResponse)
async def benchmark_detail(benchmark_id: int):
    return HTMLResponse(content=open("app/index.html").read())
