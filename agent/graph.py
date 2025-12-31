from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agent.state import AgentState
from agent.nodes import (
    research_node,
    summarize_node,
    human_approval_node,
    final_node,
)

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("research", research_node)
    graph.add_node("summarize", summarize_node)
    graph.add_node("human_approval", human_approval_node)
    graph.add_node("final", final_node)

    graph.add_edge(START, "research")
    graph.add_edge("research", "summarize")
    graph.add_edge("summarize", "human_approval")

    graph.add_conditional_edges(
        "human_approval",
        lambda s: "final" if s["approved"] else "research"
    )

    graph.add_edge("final", END)

    return graph.compile(checkpointer=InMemorySaver())
