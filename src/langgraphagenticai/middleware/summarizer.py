from langchain.agents.middleware import SummarizationMiddleware

def get_summarizer():
    return SummarizationMiddleware(
        model="llama3-70b-8192",
        trigger=("messages", 10),
        keep=("messages", 4)
    )
