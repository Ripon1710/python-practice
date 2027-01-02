from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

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

results = store.similarity_search("How much in the bicycle?", k=1)
for doc in results:
    print(doc.page_content)