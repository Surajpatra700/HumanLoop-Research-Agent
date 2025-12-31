from typing import TypedDict, List

class AgentState(TypedDict):
    query: str
    research_notes: List[str]
    summary: str
    approved: bool
