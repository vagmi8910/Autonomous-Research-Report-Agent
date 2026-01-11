import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(PROJECT_ROOT, "src")
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

import streamlit as st
from langgraphagenticai.main import run_agent
from langgraphagenticai.utils.pdf_generator import generate_pdf

st.set_page_config(page_title="Autonomous Research Agent", layout="wide")
st.title("🤖 Autonomous Research & Report Agent")

# 🔐 API KEYS (SIDEBAR)
st.sidebar.header("🔑 API Configuration")

groq_key = st.sidebar.text_input(
    "Groq API Key",
    type="password"
)

tavily_key = st.sidebar.text_input(
    "Tavily API Key",
    type="password"
)

topic = st.text_input("Enter research topic")

if "result" not in st.session_state:
    st.session_state.result = None

if st.button("Generate Report"):
    if not groq_key:
        st.error("Please enter Groq API key.")
    elif not tavily_key:
        st.error("Please enter Tavily API key.")
    elif not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Agents are researching and writing..."):
            st.session_state.result = run_agent(
                topic=topic,
                api_key=groq_key,
                tavily_api_key=tavily_key
            )

if st.session_state.result:
    result = st.session_state.result

    st.subheader("📄 Generated Report")
    st.write(result["report"])

    st.subheader("🧪 Quality Evaluation")
    st.write(result["evaluation"])

    pdf = generate_pdf(
        title=f"Research Report: {topic}",
        content=result["report"]
    )

    st.download_button(
        "⬇️ Download PDF",
        pdf,
        file_name="research_report.pdf",
        mime="application/pdf"
    )
