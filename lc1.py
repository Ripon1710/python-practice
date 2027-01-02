import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

messages = [
    SystemMessage(content="You are a friendly assistant.Always answer in short English."),
    HumanMessage(content="Say hello to Ripon in one short line."),
]

response = llm.invoke(messages)
print(response.content)