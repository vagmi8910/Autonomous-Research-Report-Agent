from langchain_groq import ChatGroq

def get_llm(api_key: str):
    if not api_key or not api_key.strip():
        raise ValueError("Groq API key is required")

    return ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=api_key,
        temperature=0.2,
        max_tokens=2048
    )
