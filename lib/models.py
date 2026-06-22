"""Pydantic models for API validation"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class BenchmarkOut(BaseModel):
    id: int
    name: str
    description: str
    rubric: dict
    created_at: str

class TaskOut(BaseModel):
    id: int
    benchmark_id: int
    prompt: str
    expected_output: Optional[str]
    metadata: dict

class RunOut(BaseModel):
    id: int
    task_id: int
    agent_name: str
    output: str
    duration_ms: int
    cost_usd: float
    status: str

class ScoreOut(BaseModel):
    id: int
    run_id: int
    criterion: str
    score: float
    max_score: float
    feedback: str

class ResultOut(BaseModel):
    task_id: int
    task_prompt: str
    run_id: int
    agent_name: str
    output: str
    duration_ms: int
    cost_usd: float
    status: str
    scores: List[ScoreOut]
