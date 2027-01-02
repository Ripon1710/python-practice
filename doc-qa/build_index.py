from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

with open("cafe.txt", "r", encoding="utf-8") as f:
    text = f.read()

doc = Document(page_content=text)
splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)
chunks = splitter.split_documents([doc])
print("Chunks:", len(chunks))

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
store = FAISS.from_documents(chunks, embeddings)
store.save_local("cafe_faiss")
print("Saved cafe_faiss")