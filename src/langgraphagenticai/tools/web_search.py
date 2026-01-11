from tavily import TavilyClient

MAX_QUERY_LENGTH = 400

def _clean_query(text: str) -> str:
    """
    Ensure query is short enough for Tavily.
    """
    text = text.strip().replace("\n", " ")
    return text[:MAX_QUERY_LENGTH]

def web_search(plan: str, api_key: str) -> str:
    if not api_key or not api_key.strip():
        raise ValueError("Tavily API key is required")

    client = TavilyClient(api_key=api_key)

    # Split planner output into lines / bullets
    queries = [
        _clean_query(line)
        for line in plan.split("\n")
        if line.strip()
    ]

    all_results = []

    for q in queries:
        try:
            result = client.search(query=q, max_results=3)
            all_results.extend(
                item["content"] for item in result["results"]
            )
        except Exception:
            # Skip bad queries instead of crashing agent
            continue

    return "\n".join(all_results)
