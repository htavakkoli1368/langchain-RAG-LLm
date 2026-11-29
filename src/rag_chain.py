
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.embeddings import get_embedding_model
from src.vector_store import (
    PERSIST_DIRECTORY,
    COLLECTION_NAME
)

load_dotenv()

# 1. Connect to existing ChromaDB
embeddiinng = get_embedding_model()

vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    persist_directory=PERSIST_DIRECTORY,
    embedding_function=embeddiinng
)

# 2. Create Retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

# 3. Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)
def debug_retrieval(question: str):
    documents = retriever.invoke(question)

    for index, document in enumerate(documents, start=1):
        print(f"\n========== CHUNK {index} ==========")
        print(document.page_content)
        print("Metadata:", document.metadata)
# 4. Format retrieved documents
def format_docs(documents):
    return "\n\n".join(
        document.page_content
        for document in documents
    )

# 5. Create Prompt Template
prompt = ChatPromptTemplate.from_template("""
You are a document question-answering assistant.

Your task is to answer questions using the provided context.
Instructions:
- Answer based only on the information available in the context.
- Consider semantically related terms when interpreting the question.
- For example, questions about technologies, technical skills,
  programming skills, or technical expertise can be answered
  using information from a section named SKILLS.
- Extract and organize relevant information from the context.
- If the required information is not available in the context,
  clearly say that you don't have enough information.
- Do not invent facts.

Context:
{context}

Question:
{question}

Answer:
""")

# 6. Build RAG Chain using LCEL
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


def ask_question(question: str):
    return rag_chain.invoke(question)


if __name__ == "__main__":
    while True:
        question = input("\nAsk a question (exit to quit): ")

        if question.lower() == "exit":
            break
      
        answer = ask_question(question)

        print("\n========== ANSWER ==========")
        print(answer)
