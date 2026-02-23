from graphs.state import ResearchState
from utils.llm_client import call_llm
from config import CFG


def planner_agent(state: ResearchState) -> ResearchState:
    topic = state["topic"]
    max_subtopics = CFG["MAX_SUBTOPICS"]

    prompt = f"""
You are a research planner.

Break the topic below into {max_subtopics} non-overlapping subtopics
that together provide maximum coverage of the topic.

Topic: "{topic}"

Return exactly {max_subtopics} lines.
Each line should be just the subtopic text, with no numbering or extra comments.
"""

    output = call_llm(prompt, max_tokens=800)
    subtopics = [line.strip() for line in output.split("\n") if line.strip()]
    subtopics = subtopics[:max_subtopics]

    print("SUBTOPICS:", len(subtopics))
    state["subtopics"] = subtopics
    return state