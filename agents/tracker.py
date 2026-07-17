"""
TrackerAgent
------------
No LLM call needed here — this is a deterministic analytics step.
It reads the performance log and computes accuracy + avg time per topic,
then flags the weakest topics (lowest accuracy, or slowest solve time).
"""

import json
from collections import defaultdict
from agents.state import PrepState


def tracker_node(state: PrepState) -> PrepState:
    with open(state["log_path"], "r") as f:
        log = json.load(f)["entries"]

    stats = defaultdict(lambda: {"correct": 0, "total": 0, "time_sum": 0})

    for entry in log:
        topic = entry["topic"]
        stats[topic]["total"] += 1
        stats[topic]["time_sum"] += entry["time_taken_min"]
        if entry["status"] == "correct":
            stats[topic]["correct"] += 1

    topic_stats = {}
    for topic, s in stats.items():
        accuracy = s["correct"] / s["total"]
        avg_time = s["time_sum"] / s["total"]
        topic_stats[topic] = {
            "accuracy": round(accuracy, 2),
            "avg_time_min": round(avg_time, 1),
            "attempts": s["total"],
        }

    # Weak = accuracy < 0.6, ranked worst-first
    weak_topics = sorted(
        [t for t, v in topic_stats.items() if v["accuracy"] < 0.6],
        key=lambda t: topic_stats[t]["accuracy"],
    )

    state["topic_stats"] = topic_stats
    state["weak_topics"] = weak_topics
    return state
