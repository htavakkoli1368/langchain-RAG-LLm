
from langchain_chroma import Chroma
from src.embeddings import get_embedding_model
from src.vector_store import (
    PERSIST_DIRECTORY,
    COLLECTION_NAME
)

embeddings = get_embedding_model()
vector_store = Chroma(
        collection_name=COLLECTION_NAME,

        persist_directory=PERSIST_DIRECTORY,

        embedding_function=embeddings
    )
def search_documents(question: str, k: int = 1):     

    results = vector_store.similarity_search_with_score(
        question,
        k=k
    )
    for index, (document, score) in enumerate(results):

        print(f"\n========== RESULT {index + 1} ==========")

        print("Content:")
        print(document.page_content)

        print("\nMetadata:")
        print(document.metadata)

        print("\nDistance:")
        print(score)


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question (exit to quit): ")

        if question.lower() == "exit":
            break

        search_documents(question)
