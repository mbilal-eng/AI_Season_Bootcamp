#  LESSON 1: Basic API Call

import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE_URL"),
)

question = input("Enter Your Prompt: ")

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user",
            "content": question,
        }
    ],
)

# print("Row response:", response.json(), "\n\n---\n\n")  # raw response object

print("GPT Response: ")

# Response is nested — dig to get the text
text = response.choices[0].message.content
print("Model replied:", text)


# # Always track token usage in production
print("\nToken usage:", response.usage)