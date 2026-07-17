"""
FastAPI server exposing:
  POST /generate-plan   -> runs Tracker -> Researcher -> Planner pipeline
  POST /review-answer   -> runs the standalone ReviewerAgent

Run with: uvicorn app.main:app --reload
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

from agents.graph import run_pipeline
from agents.reviewer import review_answer

load_dotenv()

app = FastAPI(title="Autonomous Placement-Prep Assistant")


class PlanRequest(BaseModel):
    days_remaining: int


class ReviewRequest(BaseModel):
    question: str
    student_answer: str


@app.post("/generate-plan")
def generate_plan(req: PlanRequest):
    result = run_pipeline(days_remaining=req.days_remaining)
    return {
        "weak_topics": result.get("weak_topics"),
        "topic_stats": result.get("topic_stats"),
        "curated_questions": result.get("curated_questions"),
        "daily_plan": result.get("daily_plan"),
    }


@app.post("/review-answer")
def review(req: ReviewRequest):
    feedback = review_answer(req.question, req.student_answer)
    return {"feedback": feedback}


@app.get("/")
def health():
    return {"status": "ok", "message": "Placement Prep Agent is running"}
