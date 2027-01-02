import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

history = [
    SystemMessage(content="You are a friendly assistant.Always answer in short English.")
]

while True:
    question = input("Ask anything: ")
    if question == "bye":
        break
    history.append(HumanMessage(content=question))
    response = llm.invoke(history)
    print(response.content)
    history.append(response)