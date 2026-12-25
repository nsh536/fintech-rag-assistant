import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader, PyPDFLoader, CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
db = Chroma(persist_directory="chroma_db", embedding_function=embeddings)

# Auto build DB if empty (for cloud deployment)
if db._collection.count() == 0:
    print("Building vector DB from data folder...")
    docs = []
    for file in os.listdir("data"):
        path = os.path.join("data", file)
        if file.endswith(".txt"):
            docs.extend(TextLoader(path, encoding="utf-8").load())
        elif file.endswith(".pdf"):
            docs.extend(PyPDFLoader(path).load())
        elif file.endswith(".csv"):
            docs.extend(CSVLoader(path).load())
    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    chunks = splitter.split_documents(docs)
    db.add_documents(chunks)
    print(f"DB built with {len(chunks)} chunks")

def retrieve(query, k=4):
    return db.similarity_search_with_relevance_scores(query, k=k)