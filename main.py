import getpass
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from src.ingestion import load_pdf,split_documents
load_dotenv();

if "GROQ_API_KEY" not in os.environ:
    os.environ["GROQ_API_KEY"] = getpass.getpass("Enter your Groq API key: ")

pdf_path = "data/Hossein.pdf"

documents = load_pdf(pdf_path)
print(f"Total Pages: {len(documents)}")

print(documents[0].metadata)
 
for index, document in enumerate(documents[:2]):
    print(f"\n--- Page {index + 1} ---")
    print(document.page_content[:500])
    print("\nMetadata:")
    print(document.metadata)

chunks = split_documents(documents)

for i, chunk in enumerate(chunks):

    print(f"Chunk {i + 1}")
    print("Length:", len(chunk.page_content))
    print("Start Index:", chunk.metadata["start_index"])
    print("-" * 40)

# print(f"Total chunks: {len(chunks)}")
# for index, chunk in enumerate(chunks[:5]):

#     print(f"\n========== CHUNK {index + 1} ==========")

#     print(chunk.page_content)

#     print("\nMetadata:")
#     print(chunk.metadata)