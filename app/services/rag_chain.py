# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI, OpenAIEmbeddings
# from langchain_community.vectorstores import Chroma
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.runnables import RunnablePassthrough
# from langchain_core.output_parsers import StrOutputParser
# from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
# from langchain_community.embeddings import HuggingFaceEmbeddings
# from langchain_google_genai import ChatGoogleGenerativeAI



# # Load environment variables
# load_dotenv()

# CHROMA_DIR = "chroma_db"

# def format_docs(docs):
#     """Helper function to format retrieved documents into a single string."""
#     return "\n\n".join(doc.page_content for doc in docs)

# def get_rag_chain():
#     """Builds and returns the LangChain RAG pipeline."""
    
#     # 1. Connect to ChromaDB
#     if not os.path.exists(CHROMA_DIR):
#         raise FileNotFoundError(f"Vector DB not found at {CHROMA_DIR}. Please run ingestion.py first.")

#     # vectorstore = Chroma(
#     #     persist_directory=CHROMA_DIR,
#     #     embedding_function=OpenAIEmbeddings(model="text-embedding-3-small")
#     # )
#     # vectorstore = Chroma(
#     #     persist_directory=CHROMA_DIR,
#     #     embedding_function=GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001") # <-- Updated
#     # )
#     vectorstore = Chroma(
#         persist_directory=CHROMA_DIR,
#         # Match the local embedding model
#         embedding_function=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
#     )



#     # 2. Setup Retriever
#     retriever = vectorstore.as_retriever(
#         search_type="similarity",
#         search_kwargs={"k": 3} # Retrieve top 3 most relevant chunks
#     )

#     # 3. Setup Prompt
#     system_prompt = """You are a helpful customer support bot. Use the following pieces of retrieved context to answer the question. 
#     If you don't know the answer or the answer is not in the context, just say "I apologize, but I cannot find that information. Would you like me to connect you with a human agent?" 
#     Do not make up information.

#     Context:
#     {context}

#     Question: {question}
    
#     Answer:"""
    
#     prompt = ChatPromptTemplate.from_template(system_prompt)

#     # 4. Setup LLM
#     # llm = ChatOpenAI(model="gpt-4o", temperature=0)
#     github_token = os.getenv("GITHUB_TOKEN")

#     # Setup LLM to use GitHub Models
#     # llm = ChatOpenAI(
#     #     model="gpt-4o", 
#     #     temperature=0,
#     #     api_key=github_token,
#     #     base_url="https://models.inference.ai.azure.com" # <-- The magic redirect
#     # )
#     # Remove ChatOpenAI and replace with Gemini 1.5 Flash (very fast, perfect for RAG)
#     # llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
#     llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

#     # 5. Build the Chain using LCEL (LangChain Expression Language)
#     rag_chain = (
#         {"context": retriever | format_docs, "question": RunnablePassthrough()}
#         | prompt
#         | llm
#         | StrOutputParser()
#     )

#     return rag_chain

# # Initialize the chain once when the module loads
# chain = get_rag_chain()

# def generate_answer(user_message: str) -> str:
#     """Invokes the chain with the user's message."""
#     try:
#         response = chain.invoke(user_message)
#         return response
#     except Exception as e:
#         print(f"Error generating answer: {e}")
#         return "I encountered an internal error while processing your request."


import os
from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

CHROMA_DIR = "chroma_db"

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def get_rag_chain():
    if not os.path.exists(CHROMA_DIR):
        raise FileNotFoundError("Vector DB not found. Please run ingestion.py first.")

    # 1. Connect to DB using the LOCAL embedding model
    vectorstore = Chroma(
        persist_directory=CHROMA_DIR,
        # Notice the path change here!
        embedding_function=HuggingFaceEmbeddings(model_name="./local_model")
    )

    # 2. Setup Retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    # 3. Setup Prompt
    system_prompt = """You are a helpful customer support bot. Use the following pieces of retrieved context to answer the question. 
    If you don't know the answer or the answer is not in the context, just say "I apologize, but I cannot find that information."

    Context:
    {context}

    Question: {question}
    
    Answer:"""
    
    prompt = ChatPromptTemplate.from_template(system_prompt)

    # 4. Setup LLM (This is the ONLY thing hitting Google's API now)
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

    # 5. Build Chain
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain

chain = get_rag_chain()

def generate_answer(user_message: str) -> str:
    try:
        response = chain.invoke(user_message)
        return response
    except Exception as e:
        print(f"Error generating answer: {e}")
        return "I encountered an internal error while processing your request."