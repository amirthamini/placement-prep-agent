"""
ReviewerAgent
-------------
Standalone agent (called separately from the main plan-generation graph).
Takes a question + the student's solution/answer and gives feedback:
correctness, better approach, time/space complexity notes.
"""

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

SYSTEM_PROMPT = """You are a strict but encouraging technical reviewer for a
placement test candidate. Given a question and the student's answer/solution,
respond with:
1. Verdict: Correct / Partially Correct / Incorrect
2. What's good about the approach
3. What to improve (be specific)
4. If it's a coding problem, comment on time & space complexity
Keep the whole response under 150 words."""


def get_llm():
    return ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)


def review_answer(question: str, student_answer: str) -> str:
    llm = get_llm()
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"Question: {question}\n\nStudent's Answer:\n{student_answer}"),
    ]
    response = llm.invoke(messages)
    return response.content
