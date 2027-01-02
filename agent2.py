import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

@tool
def add(a: int, b: int) -> int :
    """Add two numbers and return the result."""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""
    return a * b

@tool
def search_my_info(question: str) -> str:
    """Search Ripon's personal information for facts about Ripon, his family, his shop, his job and his studies. Use this for personal questions."""
    embddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    store = FAISS.load_local("my_faiss", embddings, allow_dangerous_deserialization=True)
    found = store.similarity_search(question, k=2)
    parts = []
    for doc in found:
        parts.append(doc.page_content)
    return "\n".join(parts)

llm = ChatGroq(model="openai/gpt-oss-120b")

agent = create_agent(
    model=llm,
    tools=[add, multiply, search_my_info],
    system_prompt="You are Ripon's assistant. Use search_my_info for persional facts about Ripon. Use the math tools for calculations. Never guess a number.",
)

def show(result):
    for m in result["messages"]:
        print(type(m).__name__, ":", m.content)
        if getattr(m, "tool_calls", None):
            print("     tool_calls:", m.tool_calls)
        print("=" * 40)

r1 = agent.invoke({"messages": [{"role": "user", "content": "How much does ramen cost in Ripon's shop?"}]})
print(r1["messages"][-1].content)

r2 = agent.invoke({"messages": [{"role": "user", "content": "What is 15 * 12?"}]})
print(r2["messages"][-1].content)