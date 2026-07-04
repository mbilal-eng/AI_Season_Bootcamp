import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE_URL")
)

# API Response Streaming
stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Write a 50 words paragraph about what is Agentic AI?"
        }
    ],
    stream=True
)

# print("Response: ", stream)

print("Response: ")
for chunk in stream:
    # if chunk has no data
    if not chunk.choices:
        continue
    
    delta = chunk.choices[0].delta.content or ""
    print(delta, end="", flush=True)  # print each token as it arrives
    
print("\n\n[stream ended]")
