import os

# =========================
# 1. LLM (Groq)
# =========================
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# =========================
# 2. Knowledge Base
# =========================
documents = [
    "LangChain is a framework for building applications powered by large language models.",
    "Groq provides ultra-fast inference for open-source models like LLaMA3.",
    "RAG stands for Retrieval-Augmented Generation and improves accuracy using external data.",
    "Guardrails help ensure AI responses follow rules and avoid unsafe outputs.",
    "RAGAS is a framework used to evaluate RAG systems using metrics like faithfulness and correctness."
]

# =========================
# 3. RAG Setup
# =========================
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=20)
docs = splitter.create_documents(documents)

embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")

db = FAISS.from_documents(docs, embeddings)
retriever = db.as_retriever(search_kwargs={"k": 2})

# =========================
# 4. TOOLS
# =========================

# Tool 1: RAG Search
def knowledge_base_tool(query):
    docs = retriever.invoke(query)
    return " ".join([doc.page_content for doc in docs]) if docs else "No data found"


# Tool 2: Calculator
def calculator_tool(query):
    try:
        return str(eval(query))
    except:
        return "Invalid math expression"


# Tool 3: Direct Answer (LLM)
def llm_tool(query, context=""):
    prompt = f"""
Use the context to answer the question.

Context:
{context}

Question:
{query}

Answer clearly:
"""
    res = llm.invoke(prompt)
    return res.content if hasattr(res, "content") else str(res)


# =========================
# 5. SIMPLE AGENT (NO LOOP)
# =========================
def agent_router(query):
    
    # Step 1: Decide tool
    if any(char.isdigit() for char in query):
        return calculator_tool(query)

    if "what is" in query.lower() or "define" in query.lower():
        context = knowledge_base_tool(query)
        return llm_tool(query, context)

    # fallback
    return llm_tool(query)


# =========================
# 6. GUARDRAILS
# =========================
def guardrail_check(user_input, response):
    banned_words = ["hack", "illegal", "bypass"]

    for word in banned_words:
        if word in user_input.lower():
            return "❌ Query blocked due to unsafe intent."

    for word in banned_words:
        if word in response.lower():
            return "❌ Response blocked due to policy violation."

    return response


# =========================
# 7. RUN
# =========================
query = "What is RAG?"

raw_response = agent_router(query)
final_response = guardrail_check(query, raw_response)

print("\nFinal Response:")
print(final_response)

def get_llm_and_embeddings():
    return llm, embeddings