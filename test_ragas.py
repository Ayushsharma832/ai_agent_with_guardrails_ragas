# =========================
# 8. RAGAS
# =========================
from ragas import evaluate
from datasets import Dataset
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.llms import LangchainLLMWrapper
from ai_agent_with_guardrails_ragas import agent_router, guardrail_check

from ai_agent_with_guardrails_ragas import get_llm_and_embeddings

llm, embeddings = get_llm_and_embeddings()

# Step 1: define your test query
query = "What is RAG?"

# Step 2: generate response
raw_response = agent_router(query)

ragas_embeddings = LangchainEmbeddingsWrapper(embeddings)
ragas_llm = LangchainLLMWrapper(llm)

data = {
    "question": [query],
    "answer": [raw_response],
    "contexts": [["RAG stands for Retrieval-Augmented Generation"]],
    "ground_truth": ["RAG is a method that combines retrieval with generation"]
}

dataset = Dataset.from_dict(data)

result = evaluate(
    dataset,
    llm=ragas_llm,
    embeddings=ragas_embeddings
)

print("\nRAGAS Result:")
print(result)