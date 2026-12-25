\# FinTech Customer Support Assistant (RAG)



AI-powered assistant that answers financial questions using only a provided knowledge base, with sources. It refuses to answer when information is not available.



\## Architecture

Documents -> Cleaning -> Chunking (300 chars, 50 overlap) -> Embeddings (BAAI/bge-small-en-v1.5) -> ChromaDB -> Retriever (Top-4, score threshold 0.35) -> Gemini (gemini-3.5-flash-lite) -> Grounded Answer + Sources



\## Tech Choices

\- \*\*Chunking:\*\* RecursiveCharacterTextSplitter, respects paragraphs/sentences. 300/50 for policy clauses.

\- \*\*Embedding:\*\* BGE-small, free, local, 384-dim, strong retrieval.

\- \*\*Vector DB:\*\* ChromaDB, simple local persistence. Qdrant/pgvector for production scale.

\- \*\*LLM:\*\* Gemini Flash Lite, fast, cheap, temperature controlled by strict prompt.

\- \*\*Hallucination Mitigation:\*\* Score threshold gate before LLM + strict prompt + citations.



\## Setup

1\. `python -m venv venv`

2\. `venv\\Scripts\\activate`

3\. `pip install -r requirements.txt`

4\. Create `.env` with `GEMINI\_API\_KEY=your\_key`

5\. Put documents in `data/` folder

6\. `python -m app.ingest`

7\. UI: `streamlit run frontend.py`

8\. API: `uvicorn main:app --reload` then open http://127.0.0.1:8000/docs



\## API

POST /chat

Request: {"question": "What is foreclosure charge?"}

Response: {"answer": "...", "sources": \[...], "grounded": true}



\## Evaluation

7 test cases: 5 in-scope, 2 out-of-scope refusal.

Accuracy: 7/7 = 100% after fixing string-match apostrophe issue (initially 86%).

Metrics: Answer correctness, refusal accuracy, citation/source relevance.

