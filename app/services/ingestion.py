# import os
# from dotenv import load_dotenv
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
# from langchain_community.vectorstores import Chroma
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
# from langchain_community.embeddings import HuggingFaceEmbeddings

# # Load environment variables
# load_dotenv()

# # Define paths relative to the project root
# DATA_DIR = "data"
# CHROMA_DIR = "chroma_db"

# def process_and_store_documents():
#     print("Starting document ingestion process...")

#     # 1. Load the raw document (ensure you have a dummy PDF here to test)
#     file_path = os.path.join(DATA_DIR, "product_manual.pdf")
    
#     if not os.path.exists(file_path):
#         print(f"Error: Could not find {file_path}. Please create a 'data' folder and add a PDF.")
#         return

#     print(f"Loading document from {file_path}...")
#     loader = PyPDFLoader(file_path)
#     documents = loader.load()

#     # 2. Chunk the text
#     print("Chunking text into smaller pieces...")
#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=1000,
#         chunk_overlap=200,
#         length_function=len
#     )
#     chunks = text_splitter.split_documents(documents)
#     print(f"Created {len(chunks)} chunks.")

#     # 3. Embed and store in ChromaDB
#     print("Generating embeddings and saving to Vector DB...")
    
#     # We clear the existing DB to prevent duplicates during testing
#     if os.path.exists(CHROMA_DIR):
#         print("Existing Chroma DB found. Overwriting...")

#     # vectorstore = Chroma.from_documents(
#     #     documents=chunks,
#     #     embedding=OpenAIEmbeddings(model="text-embedding-3-small"),
#     #     persist_directory=CHROMA_DIR
#     # )
#     github_token = os.getenv("GITHUB_TOKEN")
#     # vectorstore = Chroma.from_documents(
#     #     documents=chunks,
#     #     embedding=OpenAIEmbeddings(
#     #         model="text-embedding-3-small",
#     #         api_key=github_token,
#     #         base_url="https://models.inference.ai.azure.com" # <-- The magic redirect
#     #     ),
#     #     persist_directory=CHROMA_DIR
#     # )


#     # vectorstore = Chroma.from_documents(
#     #     documents=chunks,
#     #     embedding=GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001"), # <-- Updated
#     #     persist_directory=CHROMA_DIR
#     # )
#     vectorstore = Chroma.from_documents(
#         documents=chunks,
#         # Use a fast, highly-rated open-source model running on your machine
#         embedding=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"),
#         persist_directory=CHROMA_DIR
#     )
    
#     # vectorstore.persist()
#     print("Ingestion complete. Database is ready!")

# if __name__ == "__main__":
#     process_and_store_documents()

import os
from dotenv import load_dotenv
load_dotenv()
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


DATA_DIR = "data"
CHROMA_DIR = "chroma_db"

def process_and_store_documents():
    print("Starting document ingestion process...")

    file_path = os.path.join(DATA_DIR, "product_manual.pdf")
    
    if not os.path.exists(file_path):
        print(f"Error: Could not find {file_path}.")
        return

    print(f"Loading document from {file_path}...")
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    print("Chunking text into smaller pieces...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks.")

    print("Generating local embeddings (this runs on your machine)...")
    
    # Using local HuggingFace embeddings - ZERO API calls
    Chroma.from_documents(
        documents=chunks,
        # Notice the path change here!
        embedding=HuggingFaceEmbeddings(model_name="./local_model"),
        persist_directory=CHROMA_DIR
    )
    
    print("Ingestion complete. Database is ready!")

if __name__ == "__main__":
    process_and_store_documents()
