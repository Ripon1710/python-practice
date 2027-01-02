import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client= Groq(api_key=os.getenv("GROQ_API_KEY"))
try:
    with open("memory.json", "r") as f:
        history = json.load(f)

except:
    history = [
        {"role": "system", "content": "You are a friendly assistant. Answer in plain words only, never show code, maximum 2 lines."}
    ]
while True:
    question = input("Ask me anything: ")
    if question == "bye":
        with open("memory.json", "w") as f:
            json.dump(history, f)
        break
    history.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        max_tokens=100,
        messages=history
    )
    answer = response.choices[0].message.content
    print(answer)
    history.append({"role": "assistant", "content": answer})