from langgraphagenticai.LLMS.groqllm import get_llm

MAX_QUERY_LEN = 300

def query_node(state):
    llm = get_llm(state["api_key"])
    plan = state["plan"]

    prompt = f"""
    Convert the research plan below into 3–5 short web search queries.
    Each query must be under 300 characters.
    Return ONLY a bullet list.

    Plan:
    {plan}
    """

    response = llm.invoke(prompt).content

    queries = [
        q.strip("- ").strip()
        for q in response.split("\n")
        if q.strip()
    ]

    # Hard safety trim
    queries = [q[:MAX_QUERY_LEN] for q in queries]

    return {"search_queries": queries}
