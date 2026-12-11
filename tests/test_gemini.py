from src.ai.gemini_client import ask_gemini

response = ask_gemini(
    "You are MarketMind AI, an e-commerce business intelligence "
    "assistant. Introduce yourself in three sentences."
)

print("\nMARKETMIND AI")
print("=" * 50)
print(response)
