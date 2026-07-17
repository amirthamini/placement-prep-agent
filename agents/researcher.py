"""
ResearcherAgent
---------------
Calls the LLM (via Groq) to generate targeted practice questions
for each weak topic identified by the TrackerAgent.
"""

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from agents.state import PrepState

SYSTEM_PROMPT = """You are an expert placement test coach for an Indian engineering
college campus recruitment exam. Given a topic the student is weak in, generate
3 practice questions of increasing difficulty (easy, medium, hard) appropriate for
a written placement test. Keep questions short and numbered 1-3. No answers, just
the questions."""


def get_llm():
    # temperature kept low for consistent, focused question generation
    return ChatGroq(model="llama-3.3-70b-versatile", temperature=0.4)


def researcher_node(state: PrepState) -> PrepState:
    llm = get_llm()
    curated = {}

    for topic in state.get("weak_topics", []):
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=f"Topic: {topic}"),
        ]
        response = llm.invoke(messages)
        # split into individual questions by newline for cleaner storage
        questions = [q.strip() for q in response.content.split("\n") if q.strip()]
        curated[topic] = questions

    state["curated_questions"] = curated
    return state
