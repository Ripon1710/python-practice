import os
from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
store = FAISS.load_local("cafe_faiss", embeddings, allow_dangerous_deserialization=True)

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You answer questions about cafe Sakura. Answer only from the context. If the answer is not context, say: I don't know."),
    ("human", "Context:\n{context}\n\nQuestion: {question}"),
])

chain = prompt | llm | StrOutputParser()
splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Cafe Sakura Q&A API"}

@app.post("/ask")
def ask(data: dict):
    question = data["question"]
    found = store.similarity_search(question, k=3)
    parts = []
    for doc in found:
        parts.append(doc.page_content)
    context ="\n".join(parts)
    answer = chain.invoke({"context": context, "question": question})
    return {"question": question, "answer": answer}

@app.post("/documents")
def add_document(data: dict):
    text = data["text"]
    doc = Document(page_content=text)
    chunks = splitter.split_documents([doc])
    store.add_documents(chunks)
    store.save_local("cafe_faiss")
    return {"message": "Document added", "chunks": len(chunks)}