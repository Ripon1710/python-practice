import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

for chunk in llm.stream([HumanMessage(content="Explain Docker in 5 short line.")]):
    print(chunk.content, end="", flush=True)
print()