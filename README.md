# Autonomous Placement-Prep Assistant

A multi-agent system built with **LangGraph** and **Groq** that analyzes your
placement test performance, identifies weak topics, generates targeted
practice questions, and builds a day-by-day study plan — fully autonomously.

## Why this project

Multi-agent orchestration is one of the fastest-growing areas in applied AI
right now — Gartner reported a 1,445% surge in enterprise inquiries about
multi-agent systems between Q1 2024 and Q2 2025. This project applies that
pattern to a real, personal problem: preparing for campus placements.

## Architecture

```
                ┌──────────────┐     ┌────────────────┐     ┌───────────────┐
   log.json ───▶│ TrackerAgent │────▶│ ResearcherAgent │────▶│ PlannerAgent  │───▶ daily_plan.json
                │ (analytics)  │     │  (Groq LLM)     │     │  (Groq LLM)   │
                └──────────────┘     └────────────────┘     └───────────────┘

                ┌──────────────┐
   Q + A   ────▶│ ReviewerAgent│────▶ feedback (standalone, called on demand)
                │  (Groq LLM)  │
                └──────────────┘
```

- **TrackerAgent** — deterministic analytics over your solved-problem log; computes accuracy and average time per topic, flags weak areas
- **ResearcherAgent** — LLM agent that generates targeted practice questions for each weak topic
- **PlannerAgent** — LLM agent that turns weak topics + days remaining into a concrete daily schedule
- **ReviewerAgent** — LLM agent that reviews your answer/solution to a specific question and gives structured feedback

## Tech Stack

- **LangGraph** — agent orchestration (StateGraph)
- **Groq API** (`llama-3.3-70b-versatile`) — fast LLM inference for agent reasoning
- **FastAPI** — REST API layer
- **Pydantic / TypedDict** — shared state schema between agents

## Setup

```bash
git clone <your-repo-url>
cd placement-prep-agent
pip install -r requirements.txt
cp .env.example .env
# add your Groq API key to .env (free at console.groq.com)
```

## Usage

**Option A — CLI demo:**
```bash
python run_demo.py
```

**Option B — API server:**
```bash
uvicorn app.main:app --reload
```

Then:
```bash
curl -X POST http://localhost:8000/generate-plan -H "Content-Type: application/json" -d '{"days_remaining": 6}'

curl -X POST http://localhost:8000/review-answer -H "Content-Type: application/json" \
  -d '{"question": "Reverse a linked list", "student_answer": "iterative approach using prev/curr/next pointers, O(n) time O(1) space"}'
```

## Project structure

```
placement-prep-agent/
├── agents/
│   ├── state.py       # shared state schema (PrepState)
│   ├── tracker.py      # TrackerAgent - performance analytics
│   ├── researcher.py   # ResearcherAgent - question generation
│   ├── planner.py      # PlannerAgent - schedule generation
│   ├── reviewer.py     # ReviewerAgent - answer feedback
│   └── graph.py         # LangGraph pipeline wiring
├── app/
│   └── main.py          # FastAPI server
├── data/
│   └── performance_log.json   # sample solve-log data
├── run_demo.py           # CLI demo, no server needed
├── requirements.txt
└── .env.example
```

## Roadmap / extension ideas

- [ ] Swap linear pipeline for a **supervisor node** that dynamically routes between agents based on state (true "agentic" routing vs fixed pipeline)
- [ ] Add a **Streamlit** or React frontend to log solved problems and view your plan
- [ ] Persist state across runs (SQLite instead of a static JSON log)
- [ ] Add an MCP server wrapper so any MCP-compatible client (e.g. Claude Desktop) can call this as a tool
- [ ] Add a `CoderAgent` that pulls actual LeetCode/GFG problem links via API instead of LLM-generated questions

## License

MIT
