import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import BaseModel

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

class Job(BaseModel):
    title: str
    wage: int
    place: str

structured_llm = llm.with_structured_output(Job)
text = "セブン-イレブン ハートイン JR三ノ宮駅東口店、時給1,230円、神戸市中央区、三ノ宮駅徒歩1分"

job = structured_llm.invoke(text)
print(job)
print(job.title)
print(job.wage)