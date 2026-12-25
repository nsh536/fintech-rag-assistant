import os
from langchain_community.document_loaders import TextLoader, PyPDFLoader, CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

DATA_DIR = "data"
DB_DIR = "chroma_db"

def load_documents():
    docs = []
    for file in os.listdir(DATA_DIR):
        path = os.path.join(DATA_DIR, file)
        if file.endswith(".txt"):
            docs.extend(TextLoader(path, encoding="utf-8").load())
        elif file.endswith(".pdf"):
            docs.extend(PyPDFLoader(path).load())
        elif file.endswith(".csv"):
            docs.extend(CSVLoader(path).load())
        print(f"Loaded: {file}")
    return docs

def main():
    docs = load_documents()
    print(f"Total documents: {len(docs)}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
	chunk_overlap=50,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    chunks = splitter.split_documents(docs)
    print(f"Total chunks: {len(chunks)}")
    print("First chunk:", chunks[0].page_content[:200])

    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

    db = Chroma.from_documents(chunks, embeddings, persist_directory=DB_DIR)
    print("Vector DB created successfully in chroma_db folder")

if __name__ == "__main__":
    main()