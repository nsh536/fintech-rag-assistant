from app.llm import ask

q = "What is the foreclosure charge for personal loan?"
answer, sources = ask(q)
print("ANSWER:", answer)
print("\nSOURCES:", sources)

print("\n--- Out of scope test ---")
answer, sources = ask("What is Bitcoin price today?")
print("ANSWER:", answer)