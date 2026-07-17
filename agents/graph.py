"""
Builds the LangGraph StateGraph that orchestrates:
  Tracker -> Researcher -> Planner

This is the "supervisor-less" linear pipeline pattern — simplest way to
start with multi-agent orchestration. You can later swap this for a
supervisor/orchestrator node that routes dynamically between agents.
"""

from langgraph.graph import StateGraph, START, END
from agents.state import PrepState
from agents.tracker import tracker_node
from agents.researcher import researcher_node
from agents.planner import planner_node


def build_graph():
    graph = StateGraph(PrepState)

    graph.add_node("tracker", tracker_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("planner", planner_node)

    graph.add_edge(START, "tracker")
    graph.add_edge("tracker", "researcher")
    graph.add_edge("researcher", "planner")
    graph.add_edge("planner", END)

    return graph.compile()


def run_pipeline(days_remaining: int, log_path: str = "data/performance_log.json") -> PrepState:
    app = build_graph()
    initial_state: PrepState = {
        "days_remaining": days_remaining,
        "log_path": log_path,
    }
    final_state = app.invoke(initial_state)
    return final_state
