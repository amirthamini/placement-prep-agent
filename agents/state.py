"""
Shared state that flows between agents in the LangGraph workflow.
Every node reads from and writes to this single state object.
"""

from typing import TypedDict, List, Dict, Optional


class PrepState(TypedDict, total=False):
    # --- inputs ---
    days_remaining: int                    # e.g. 6 days left before the test
    log_path: str                          # path to performance_log.json

    # --- populated by TrackerAgent ---
    weak_topics: List[str]                 # topics with low accuracy / high time
    topic_stats: Dict[str, Dict]           # {topic: {accuracy, avg_time, attempts}}

    # --- populated by ResearcherAgent ---
    curated_questions: Dict[str, List[str]]  # {topic: [question, question, ...]}

    # --- populated by PlannerAgent ---
    daily_plan: List[Dict]                 # [{day, focus_topics, tasks}]

    # --- populated by ReviewerAgent (used separately, not in main graph) ---
    review_feedback: Optional[str]
