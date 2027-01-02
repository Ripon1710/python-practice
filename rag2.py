import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

texts = [
    "Ripon lives in Kobe, Japan and studies IT at Kobe Denshi.",

    "The Duranta Avenger Premier bicycle costs 6772 taka on Othoba.",

    "Ripon's younger brother is 8 years old and lives in Bangladesh.",

    "Ripon works part-time at Yamato from 5 to 8 in the morning.",

    "Rafsa's birthday is on 24 January.",
]

store = InMemoryVectorStore(embeddings)
store.add_texts(texts)

question = "What is Ripon's phone number?"
found = store.similarity_search(question, k=2)

parts = []
for doc in found:
    parts.append(doc.page_content)
context = "\n".join(parts)

print("---Context---")
print(context)
print("-------------")

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer only from context. If the answer is not in the context, say: I don't know."),
    ("human", "Context:\n{context}\n\nQuestion: {question}"),
])

chain = prompt | llm | StrOutputParser()
answer = chain.invoke({"context": context, "question": question})
print(answer)