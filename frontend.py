import streamlit as st
from app.llm import ask

st.set_page_config(page_title="FinTech Support Assistant", page_icon="💰")
st.title("💰 FinTech Customer Support Assistant")
st.write("Ask questions about loans, credit cards, and policies. Answers are grounded in the knowledge base.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for s in msg["sources"]:
                    st.write(f"**{s['source']}** | Score: {s['score']}")
                    st.write(s["text"])

question = st.chat_input("Ask a financial question...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base..."):
            answer, sources = ask(question)
        st.write(answer)
        if sources:
            with st.expander("Sources"):
                for s in sources:
                    st.write(f"**{s['source']}** | Score: {s['score']}")
                    st.write(s["text"])

    st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})