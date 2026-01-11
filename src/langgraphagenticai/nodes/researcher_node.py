from langgraphagenticai.tools.web_search import web_search

def researcher_node(state):
    queries = state["search_queries"]
    tavily_key = state["tavily_api_key"]

    all_notes = []

    for q in queries:
        try:
            notes = web_search(q, tavily_key)
            all_notes.append(notes)
        except Exception:
            continue

    combined = "\n".join(all_notes)

    return {
        "research_notes": combined,
        "research_length": len(combined.split())
    }
