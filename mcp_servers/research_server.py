def research(topic: str) -> str:
    """
    Research a technical topic and return findings.

    Args:
        topic (str): topic to research

    Returns:
        str: research notes
    """
    return (
        f"Research Findings on {topic}:\n"
        "- Groq is extremely fast for inference\n"
        "- Tool calling works but does NOT support nested calls\n"
        "- Best for single-step or supervised agents\n"
    )
