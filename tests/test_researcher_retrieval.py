
from src.rag.retriever import retrieve_documents

question = "Why might late deliveries affect customer satisfaction?"

results = retrieve_documents(question, top_k=3)

print("\n--- RETRIEVED BUSINESS KNOWLEDGE ---")

for i, result in enumerate(results, start=1):
    print(f"\nDocument {i}")
    print("Source:", result.get("source", result.get("filename")))
    print("Content:", result.get("content", result.get("text")))
    print("Similarity:", result.get("similarity"))
