from langgraph.graph import StateGraph, END
from langgraphagenticai.state.research_state import ResearchState

from langgraphagenticai.nodes.planner_node import planner_node
from langgraphagenticai.nodes.query_node import query_node   # 🆕
from langgraphagenticai.nodes.researcher_node import researcher_node
from langgraphagenticai.nodes.writer_node import writer_node
from langgraphagenticai.nodes.judge_node import judge_node

def build_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("planner", planner_node)
    graph.add_node("query_generator", query_node)   # 🆕
    graph.add_node("researcher", researcher_node)
    graph.add_node("writer", writer_node)
    graph.add_node("judge", judge_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "query_generator")
    graph.add_edge("query_generator", "researcher")
    graph.add_edge("researcher", "writer")
    graph.add_edge("writer", "judge")

    def retry_or_end(state):
        if state["research_length"] < 300:
            return "researcher"
        return END

    graph.add_conditional_edges("judge", retry_or_end)

    return graph.compile()
