from app.llm import ask

test_cases = [
    ("What is the foreclosure charge for personal loan?", "3%"),
    ("What is the processing fee?", "2%"),
    ("What is late payment fee for credit card?", "500"),
    ("What is home loan interest rate?", "8.50%"),
    ("What is maximum home loan tenure?", "30 years"),
    ("What is Bitcoin price today?", "knowledge base"),
    ("Who won the cricket match?", "knowledge base"),
]

correct = 0
for q, expected in test_cases:
    answer, sources = ask(q)
    ok = expected.lower() in answer.lower()
    correct += ok
    print(f"{'PASS' if ok else 'FAIL'} | {q} | {answer[:80]}")

print(f"\nAccuracy: {correct}/{len(test_cases)} = {correct/len(test_cases)*100:.0f}%")