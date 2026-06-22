"""Database setup and models for Agent Benchmark Lab"""
import os
import json
from sqlalchemy import create_engine, Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./benchmarks.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Benchmark(Base):
    __tablename__ = "benchmarks"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, default="")
    rubric = Column(Text, default="{}")
    created_at = Column(DateTime, default=datetime.utcnow)
    tasks = relationship("Task", back_populates="benchmark", cascade="all, delete")

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    benchmark_id = Column(Integer, ForeignKey("benchmarks.id"), nullable=False)
    prompt = Column(Text, nullable=False)
    expected_output = Column(Text)
    meta = Column(Text, default="{}")
    created_at = Column(DateTime, default=datetime.utcnow)
    benchmark = relationship("Benchmark", back_populates="tasks")
    runs = relationship("Run", back_populates="task", cascade="all, delete")

class Run(Base):
    __tablename__ = "runs"
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False)
    agent_name = Column(String(100), default="gpt-4o")
    prompt = Column(Text, default="")
    output = Column(Text, default="")
    duration_ms = Column(Integer, default=0)
    cost_usd = Column(Float, default=0.0)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    task = relationship("Task", back_populates="runs")
    scores = relationship("Score", back_populates="run", cascade="all, delete")

class Score(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True, index=True)
    run_id = Column(Integer, ForeignKey("runs.id"), nullable=False)
    criterion = Column(String(100), nullable=False)
    score = Column(Float, nullable=False, default=0)
    max_score = Column(Float, default=100)
    feedback = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
    run = relationship("Run", back_populates="scores")

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def seed_demo_data():
    """Seed with realistic demo data"""
    db = SessionLocal()
    try:
        # Check if already seeded
        if db.query(Benchmark).first():
            return
        
        b = Benchmark(
            name="Customer Support Response Quality",
            description="Evaluate AI agents on their ability to handle customer support tickets with empathy, accuracy, and resolution.",
            rubric=json.dumps({
                "criteria": [
                    {"name": "accuracy", "description": "Factual correctness of the response", "weight": 0.4},
                    {"name": "empathy", "description": "Shows understanding of customer frustration", "weight": 0.3},
                    {"name": "resolution", "description": "Provides a clear next step or solution", "weight": 0.2},
                    {"name": "tone", "description": "Professional and friendly tone", "weight": 0.1}
                ]
            })
        )
        db.add(b)
        db.commit()
        db.refresh(b)
        
        tasks_data = [
            ("A customer reports their order arrived damaged. They ordered a blue ceramic vase (Order #45678) and received a broken clear glass one. Write a response that acknowledges their frustration and provides a resolution.", "Acknowledge the error, apologize, offer replacement or refund"),
            ("A customer wants to cancel their subscription but doesn't see the cancel button. They're frustrated and considering leaving a negative review. Respond with empathy and clear instructions.", "Show empathy, provide clear cancellation steps, offer retention incentive"),
            ("A customer received the wrong size in their clothing order. They need the correct size for an event this weekend and are worried it won't arrive in time. Write a response.", "Acknowledge urgency, offer expedited shipping for correct item, provide return label for wrong item"),
        ]
        
        for prompt, expected in tasks_data:
            t = Task(benchmark_id=b.id, prompt=prompt, expected_output=expected)
            db.add(t)
            db.commit()
            db.refresh(t)
            
            # Add mock runs
            import random
            for agent, base_score in [("gpt-4o", 88), ("claude-sonnet-4", 92), ("gemini-2-flash", 84)]:
                output = f"Dear valued customer,\n\nThank you for reaching out. {agent} response: I sincerely apologize for this experience. Let me help resolve this right away...\n\nBest support team"
                r = Run(task_id=t.id, agent_name=agent, prompt=prompt, output=output, duration_ms=random.randint(800, 2500), cost_usd=round(random.uniform(0.01, 0.04), 4), status="completed")
                db.add(r)
                db.commit()
                db.refresh(r)
                for criterion, score_adj in [("accuracy", 0), ("empathy", -2), ("resolution", 3), ("tone", 1)]:
                    s = Score(run_id=r.id, criterion=criterion, score=min(100, base_score + score_adj + random.randint(-3, 3)), max_score=100, feedback=f"{criterion.capitalize()} score for {agent}")
                    db.add(s)
            db.commit()
    finally:
        db.close()
