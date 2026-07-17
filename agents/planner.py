"""
PlannerAgent
------------
Uses the LLM to turn weak-topic data + curated questions into a
concrete day-by-day schedule that fits the days remaining before the test.
"""

import json
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from agents.state import PrepState

SYSTEM_PROMPT = """You are a study-planning agent for a student preparing for a
campus placement written test. You will be given:
- number of days remaining
- a list of weak topics ranked worst-first
- topic stats (accuracy, avg time per attempt)

Produce a JSON array, one object per day, with fields:
  "day": integer,
  "focus_topics": [list of 1-2 topics for that day],
  "tasks": [short list of concrete tasks, e.g. "Solve 10 DP problems from Striver sheet"]

Prioritize the weakest topics earliest. Reserve the last 1 day for full mock tests
and revision only. Respond with ONLY the JSON array, no prose, no markdown fences."""


def get_llm():
    return ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)


def planner_node(state: PrepState) -> PrepState:
    llm = get_llm()

    payload = {
        "days_remaining": state.get("days_remaining"),
        "weak_topics": state.get("weak_topics"),
        "topic_stats": state.get("topic_stats"),
    }

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=json.dumps(payload)),
    ]
    response = llm.invoke(messages)

    try:
        daily_plan = json.loads(response.content)
    except json.JSONDecodeError:
        # fall back to raw text if the model didn't return clean JSON
        daily_plan = [{"day": 0, "focus_topics": [], "tasks": [response.content]}]

    state["daily_plan"] = daily_plan
    return state
