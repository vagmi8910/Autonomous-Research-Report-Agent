from langgraphagenticai.LLMS.groqllm import get_llm



def judge_node(state):
    llm = get_llm(state["api_key"])
    report = state["report"]

    prompt = f"""
    Evaluate the following report.
    Give a score between 0 and 1 and explain briefly.

    Report:
    {report}
    """

    evaluation = llm.invoke(prompt).content
    score = 0.9 if "0." in evaluation else 0.6

    return {
        "quality_score": score,
        "evaluation": evaluation
    }
