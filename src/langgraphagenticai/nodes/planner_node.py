from langgraphagenticai.LLMS.groqllm import get_llm



def planner_node(state):
    llm = get_llm(state["api_key"])
    topic = state["topic"]

    prompt = f"""
    Create 4–6 concise research questions for the topic below.

    Topic: {topic}
    """

    plan = llm.invoke(prompt).content
    return {"plan": plan}
