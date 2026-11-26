
from langchain_chroma import Chroma
from src.embeddings import get_embedding_model


PERSIST_DIRECTORY = "chroma_db"

COLLECTION_NAME = "hossein_resume"


def create_vector_store(chunks):

    embeddings = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=chunks,

        embedding=embeddings,

        collection_name=COLLECTION_NAME,

        persist_directory=PERSIST_DIRECTORY,

        collection_metadata={
            "hnsw:space": "cosine"
        }
    )

    return vector_store
