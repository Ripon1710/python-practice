import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

history = [
    {"role": "system", "content": "You are a friendly assistant. Always answer in short English."}
]

while True:
    question =  input("Ask me anything: ")
    if question == "bye":
        print("Bye. When you wanto to anything then aske me anytime.")
        break
    history.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=history
    )
    answer = response.choices[0].message.content
    print(answer)
    history.append({"role": "assistant", "content": answer})