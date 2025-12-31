from langchain.chat_models import init_chat_model
from agent.state import AgentState
from agent.tools import research_tool
from dotenv import load_dotenv
import os

load_dotenv()

# LLM
llm = init_chat_model(
    model="llama-3.3-70b-versatile",
    model_provider="groq",
    temperature=0
)

llm_with_tools = llm.bind_tools([research_tool])


def research_node(state: AgentState) -> AgentState:
    """Calls research tool"""
    result = research_tool.invoke(state["query"])
    state["research_notes"] = [result]
    return state


def summarize_node(state: AgentState) -> AgentState:
    """Summarizes research"""
    prompt = (
        "Summarize the following research into a short decision-ready summary:\n\n"
        + "\n".join(state["research_notes"])
    )
    response = llm.invoke(prompt)
    state["summary"] = response.content
    return state


def human_approval_node(state: AgentState) -> AgentState:
    """Human-in-the-loop approval"""
    print("\n--- AGENT SUMMARY ---")
    print(state["summary"])
    decision = input("\nApprove this conclusion? (y/n): ")
    state["approved"] = decision.lower() == "y"
    return state


def final_node(state: AgentState) -> AgentState:
    """Final decision"""
    if state["approved"]:
        state["summary"] += "\n\n✅ Approved by human."
    else:
        state["summary"] += "\n\n❌ Rejected by human."
    return state
