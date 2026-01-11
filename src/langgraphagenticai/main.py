from langgraphagenticai.graph.graph_builder import build_graph
from langgraph.checkpoint.memory import InMemorySaver

def run_agent(topic: str, api_key: str, tavily_api_key: str):
    graph = build_graph()
    return graph.invoke(
        {
            "topic": topic,
            "api_key": api_key,
            "tavily_api_key": tavily_api_key
        },
        config={"checkpointer": InMemorySaver()}
    )
