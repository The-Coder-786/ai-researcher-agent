import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

# 1. Configuration
VECTOR_STORE_PATH = "./chroma_db"
# We use a free, local model for embeddings so you don't pay OpenAI
EMBEDDING_MODEL = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def ingest_pdf(pdf_path: str):
    """Reads a PDF and stores it in the 'Brain' (Vector DB)"""
    print(f"Loading PDF from: {pdf_path}...")
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    print(f"Loaded {len(docs)} pages.")

    # Split text into small chunks so the AI can digest it
    print("Splitting text...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    print(f"Created {len(splits)} text chunks.")

    # Convert text to numbers (Embeddings) and store
    print("Embedding data into Vector Database (this might take a moment)...")
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=EMBEDDING_MODEL,
        persist_directory=VECTOR_STORE_PATH
    )
    print("Success! PDF ingested into the Brain.")
    return vectorstore

def get_retriever():
    """Returns the tool that allows the AI to search the database"""
    vectorstore = Chroma(
        persist_directory=VECTOR_STORE_PATH,
        embedding_function=EMBEDDING_MODEL  # <--- The fix
    )
    # Search for the top 3 most relevant chunks
    return vectorstore.as_retriever(search_kwargs={"k": 3})

# --- RUN THIS ONLY WHEN YOU ADD A NEW PDF ---
if __name__ == "__main__":
    # CHANGE THIS to match your exact file name
    pdf_filename = "data\Helmet.pdf" 
    
    if os.path.exists(pdf_filename):
        ingest_pdf(pdf_filename)
    else:
        print(f"Error: Could not find file at {pdf_filename}. Did you create the 'data' folder?")