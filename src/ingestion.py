from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_pdf(file_path:str) :

    loader = PyPDFLoader(file_path)
    print("test length of document")
    documents = loader.load()
    print(len(documents))
    return documents

def split_documents(document):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        length_function=len,
        add_start_index=True
    )



    data = text_splitter.split_text("i am  hossein tavakkoli ");
    print("text-spliteter with  split_text")
    print(data)

    chunks = text_splitter.split_documents(document)
    return chunks;