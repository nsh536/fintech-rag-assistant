from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
db = Chroma(persist_directory="chroma_db", embedding_function=embeddings)

def retrieve(query, k=4):
    results = db.similarity_search_with_relevance_scores(query, k=k)
    return results