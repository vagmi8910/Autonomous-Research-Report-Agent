from typing import TypedDict, List

class ResearchState(TypedDict):
    topic: str
    api_key: str
    tavily_api_key: str

    plan: str
    search_queries: List[str]   # 🆕 NEW

    research_notes: str
    research_length: int

    report: str
    quality_score: float
    evaluation: str
