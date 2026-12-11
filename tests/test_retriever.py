
from src.rag.retriever import (
    build_vector_store,
    retrieve_documents,
)

build_vector_store()

question = "How is late delivery calculated?"

results = retrieve_documents(question, top_k=3)

print("\nRetrieved documents:")

for result in results:
    print("\nSource:", result["source"])
    print("Similarity:", round(result["similarity"], 4))
    print("Content:", result["content"][:300])
