
from src.ingestion import load_pdf, split_documents
from src.vector_store import create_vector_store


PDF_PATH = "data/Hossein.pdf"


# Step 1: Load PDF
documents = load_pdf(PDF_PATH)

print("Pages:", len(documents))


# Step 2: Split documents
chunks = split_documents(documents)

print("Chunks:", len(chunks))


# Step 3: Create Vector Database
vector_store = create_vector_store(chunks)

print("Vector Database created successfully!")

print("Stored documents:", vector_store._collection.count())
