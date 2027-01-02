import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.tools import tool

load_dotenv()

@tool
def add(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the result"""
    return a * b

llm = ChatGroq(model="openai/gpt-oss-120b")

agent = create_agent(
    model=llm,
    tools=[add, multiply],
    system_prompt="You are a careful calculator. Always use your tools for math, one step at a time.",
)

result = agent.invoke({"messages": [{"role": "user", "content": "what is (23+7) * 6?"}]})

for m in result["messages"]:
    print(type(m).__name__, ":", m.content)
    if getattr(m, "tool_calls", None):
        print("     tool_calls:", m.tool_calls)

print("Final:", result["messages"][-1].content)