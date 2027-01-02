import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly assistant. Always answer in short English."),
    ("human", "Explain {topic} in one line for a beginner."),
])

chain = prompt | llm | StrOutputParser()

answer =chain.invoke({"topic": "PostgreSQL"})
print(answer)