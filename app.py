import os
from langchain_groq import ChatGroq
from ai_agent_with_guardrails_ragas import agent_router, guardrail_check

# keep everything you already wrote above (RAG, FAISS, tools, etc.)

# =========================
# WRAP INTO FUNCTION
# =========================
def run_agent(query: str):
    raw_response = agent_router(query)
    final_response = guardrail_check(query, raw_response)

    return {
        "response": final_response
    }

import gradio as gr

def chat(query):
    result = run_agent(query)
    return result["response"]

demo = gr.Interface(
    fn=chat,
    inputs="text",
    outputs="text",
    title="AI Agent (LangChain + RAG + Guardrails + RAGAS)"
)

demo.launch()