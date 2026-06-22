"""Tests for Agent Benchmark Lab"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from lib.database import init_db, seed_demo_data

client = TestClient(app)

def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_list_benchmarks():
    r = client.get("/api/benchmarks")
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_create_benchmark():
    r = client.post("/api/benchmarks", json={
        "name": "Test Benchmark",
        "description": "A test benchmark",
        "rubric": {"criteria": [{"name": "accuracy", "weight": 1}]}
    })
    assert r.status_code == 200
    assert "id" in r.json()

def test_benchmark_crud():
    # Create
    r = client.post("/api/benchmarks", json={
        "name": "CRUD Test", "description": "", "rubric": {}
    })
    bid = r.json()["id"]
    # Read
    r = client.get(f"/api/benchmarks/{bid}")
    assert r.status_code == 200
    assert r.json()["name"] == "CRUD Test"
    # Delete
    r = client.delete(f"/api/benchmarks/{bid}")
    assert r.status_code == 200

def test_create_task():
    # Create benchmark first
    b = client.post("/api/benchmarks", json={"name": "Task Test", "description": "", "rubric": {}})
    bid = b.json()["id"]
    r = client.post("/api/tasks", json={
        "benchmark_id": bid,
        "prompt": "Test prompt",
        "expected_output": "Expected output"
    })
    assert r.status_code == 200

def test_create_run():
    b = client.post("/api/benchmarks", json={"name": "Run Test", "description": "", "rubric": {}})
    bid = b.json()["id"]
    t = client.post("/api/tasks", json={"benchmark_id": bid, "prompt": "Test"})
    tid = t.json()["id"]
    r = client.post("/api/runs", json={
        "task_id": tid, "agent_name": "gpt-4o",
        "prompt": "Test", "output": "Test output",
        "duration_ms": 1000, "cost_usd": 0.02, "status": "completed"
    })
    assert r.status_code == 200

def test_create_score():
    b = client.post("/api/benchmarks", json={"name": "Score Test", "description": "", "rubric": {}})
    bid = b.json()["id"]
    t = client.post("/api/tasks", json={"benchmark_id": bid, "prompt": "Test"})
    tid = t.json()["id"]
    r = client.post("/api/runs", json={
        "task_id": tid, "agent_name": "test",
        "prompt": "Test", "output": "Test",
        "duration_ms": 100, "cost_usd": 0.01, "status": "completed"
    })
    rid = r.json()["id"]
    s = client.post("/api/scores", json={
        "run_id": rid, "criterion": "accuracy",
        "score": 85, "max_score": 100, "feedback": "Good"
    })
    assert s.status_code == 200
    assert s.json()["score"] == 85

def test_frontend_loads():
    r = client.get("/")
    assert r.status_code == 200
    assert "<title>" in r.text
    assert "Agent Benchmark Lab" in r.text

def test_404_benchmark():
    r = client.get("/api/benchmarks/99999")
    assert r.status_code == 404
