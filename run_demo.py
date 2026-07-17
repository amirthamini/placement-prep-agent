"""
Quick CLI demo — run the full pipeline and pretty-print the result,
without needing to start the FastAPI server. Useful for local testing
and for a GIF/screenshot in your README.

Usage: python run_demo.py
"""

import json
from dotenv import load_dotenv
from agents.graph import run_pipeline

load_dotenv()

if __name__ == "__main__":
    days_left = int(input("Days remaining until your test: ") or 6)
    print("\nRunning Tracker -> Researcher -> Planner pipeline...\n")

    result = run_pipeline(days_remaining=days_left)

    print("=" * 60)
    print("WEAK TOPICS (worst-first)")
    print("=" * 60)
    for t in result.get("weak_topics", []):
        stats = result["topic_stats"][t]
        print(f"  - {t}: accuracy={stats['accuracy']*100:.0f}%, avg_time={stats['avg_time_min']}min")

    print("\n" + "=" * 60)
    print("CURATED PRACTICE QUESTIONS")
    print("=" * 60)
    for topic, qs in result.get("curated_questions", {}).items():
        print(f"\n{topic}:")
        for q in qs:
            print(f"  {q}")

    print("\n" + "=" * 60)
    print("DAILY PLAN")
    print("=" * 60)
    print(json.dumps(result.get("daily_plan", []), indent=2))
