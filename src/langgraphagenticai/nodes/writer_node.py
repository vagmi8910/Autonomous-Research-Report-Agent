from langgraphagenticai.LLMS.groqllm import get_llm


def writer_node(state):
    llm = get_llm(state["api_key"])

    topic = state["topic"]
    notes = state["research_notes"]

    prompt = f"""
    Write a structured research report.

    Topic: {topic}

    Notes:
    {notes}

    Sections:
    - Introduction
    - Key Findings
    - Challenges
    - Conclusion
    """

    report = llm.invoke(prompt).content
    return {"report": report}
