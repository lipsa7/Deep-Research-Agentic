from langgraph.graph import StateGraph, END
from graphs.state import ResearchState
from agents.planner_agent import planner_agent
from agents.research_agent import research_agent
from agents.dedup_agent import dedup_agent
from agents.outline_agent import outline_agent
from agents.expand_agent import expand_agent


def build_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("plan", planner_agent)
    graph.add_node("research", research_agent)
    graph.add_node("dedup", dedup_agent)
    graph.add_node("outline", outline_agent)
    graph.add_node("expand", expand_agent)

    graph.set_entry_point("plan")
    graph.add_edge("plan", "research")
    graph.add_edge("research", "dedup")
    graph.add_edge("dedup", "outline")
    graph.add_edge("outline", "expand")
    graph.add_edge("expand", END)

    return graph.compile()