from langchain.tools import tool

@tool
def research_tool(topic: str) -> str:
    """
    Research a technical topic and return findings.
    """
    return (
        f"Research Findings on {topic}:\n"
        "- Groq is extremely fast\n"
        "- Tool chaining is limited\n"
        "- Suitable for agentic workflows with control"
    )
