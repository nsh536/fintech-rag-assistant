import os
from dotenv import load_dotenv
import google.generativeai as genai
from app.retriever import retrieve

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-3.5-flash-lite")

def ask(question):
    results = retrieve(question)

    if not results or results[0][1] < 0.35:
        return "I don't have this information in the knowledge base.", []

    context = ""
    sources = []
    for doc, score in results:
        context += doc.page_content + "\n\n"
        sources.append({"source": doc.metadata.get("source"), "score": round(float(score), 3), "text": doc.page_content})

    prompt = f"""
You are a FinTech support assistant. Answer ONLY from the context below.
If answer is not in context, reply exactly: I don't have this information in the knowledge base.
Do not guess numbers or percentages. Be concise.

Context:
{context}

Question: {question}
Answer:
"""
    response = model.generate_content(prompt)
    return response.text, sources