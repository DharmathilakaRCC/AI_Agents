from pathlib import Path
import hashlib

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "lab6_knowledge"


# ==========================================
# INITIALIZE MODELS
# ==========================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)


# ==========================================
# GET VECTOR DATABASE
# ==========================================

def get_vectorstore():

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(DB_DIR)
    )


# ==========================================
# INDEX PDF DOCUMENTS
# ==========================================

def index_documents():

    pdf_files = list(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        print("❌ No PDF files found in the data folder.")
        return

    vectorstore = get_vectorstore()

    # Check if documents already exist
    existing_data = vectorstore.get()

    if existing_data["ids"]:
        print("📚 Documents are already indexed.")
        return

    all_documents = []

    for pdf_file in pdf_files:

        print(f"📄 Loading: {pdf_file.name}")

        loader = PyMuPDFLoader(str(pdf_file))
        documents = loader.load()

        for document in documents:
            document.metadata["filename"] = pdf_file.name

        all_documents.extend(documents)

    # Split documents into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(all_documents)

    # Create unique IDs
    chunk_ids = []

    for i, chunk in enumerate(chunks):

        content_hash = hashlib.md5(
            chunk.page_content.encode()
        ).hexdigest()

        chunk_ids.append(
            f"chunk_{i}_{content_hash}"
        )

    # Add documents to ChromaDB
    vectorstore.add_documents(
        documents=chunks,
        ids=chunk_ids
    )

    print(f"✅ Successfully indexed {len(chunks)} chunks!")


# ==========================================
# RAG SEARCH
# ==========================================

def ask_rag(question):

    vectorstore = get_vectorstore()

    # Retrieve relevant document chunks
    documents = vectorstore.similarity_search(
        question,
        k=4
    )

    if not documents:
        return "No relevant information found."

    context = "\n\n".join(
        [
            f"[Source: {doc.metadata.get('filename', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in documents
        ]
    )

    prompt = f"""
You are a helpful University AI Assistant.

Answer the user's question using ONLY the provided context.

If the answer is not available in the context, clearly say:
"I could not find that information in the university documents."

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("📚 RAG-Powered AI Agent")
    print("========================")

    # Index documents first
    index_documents()

    print("\n🤖 RAG Agent Ready!")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            print("Goodbye! 👋")
            break

        answer = ask_rag(question)

        print("\n🤖 Agent:")
        print(answer)
        print()