"""
STUDENT TASKS — LLM API Calling with Python
============================================
Complete each task using what you learned in lessons 01–04.
Each task has a description, hints, and a starter template.

Run your solution:  python tasks.py
"""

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
MODEL = os.getenv("MODEL")


# ===========================================================
# TASK 1 — Ask Anything
# ===========================================================
# Make one API call asking the model any question you want.
# Print the model's reply.
#
# Hint: See 01_basic_call.py

def task1():
    print("=== TASK 1: Ask Anything ===")
    # YOUR CODE HERE
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{
            "role": "user",
            "content": "What is the capital of Pakistan?, write your answer in one word" 
            }],
    )
    
    print("Model Replied:", response.choices[0].message.content)



# ===========================================================
# TASK 2 — Q&A Bot (Loop)
# ===========================================================
# Build a simple loop:
#   1. Ask user to type a question (input())
#   2. Send it to the model
#   3. Print the answer
#   4. Repeat until user types "quit"
#
# Hint: use a while loop + 01_basic_call.py pattern

def task2():
    print("=== TASK 2: Q&A Bot ===")
    print("Type 'quit' to exit.\n")
    # YOUR CODE HERE
    prompt = input("Enter Your Prompt: ")
    while prompt.lower() != "quit":
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{
                "role":"user",
                "content": prompt,
            }]
        )
        print("Replied: ", response.choices[0].message.content)
        prompt = input("Enter your prompt or type 'quit' to exit: ")



# ===========================================================
# TASK 3 — Chatbot with Memory
# ===========================================================
# Same as Task 2 BUT the bot remembers the full conversation.
# Test it: tell it your name, then later ask "what is my name?"
#
# Hint: See 03_chat_history.py — maintain a history list

def task3():
    print("=== TASK 3: Chatbot with Memory ===")
    print("Type 'quit' to exit.\n")
    history = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]
    # YOUR CODE HERE
    prompt = input("Enter Your Prompt: ")
    
    while prompt.lower() != "quit":
        history.append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model=MODEL,
            messages=history
        )
        print("Replied: ", response.choices[0].message.content)
        # add last replay to history so next turn remembers it
        history.append({"role": "assistant", "content": response.choices[0].message.content})
        prompt = input("Enter your prompt or type 'quit' to exit: ")

    print("Goodbye!")
    print("Full history sent on last call:")
    import json
    print(json.dumps(history, indent=2))




# ===========================================================
# TASK 4 — Streaming Chatbot
# ===========================================================
# Same as Task 3 BUT stream the response token-by-token
# so it feels faster to the user.
#
# Hint: See 02_streaming.py — stream=True + for chunk in stream

def task4():
    print("=== TASK 4: Streaming Chatbot ===")
    print("Type 'quit' to exit.\n")
    history = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]
    # YOUR CODE HERE
    prompt = input("Enter Your Prompt: ")
    while prompt.lower() != "quit":
        history.append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model = MODEL,
            messages=history,
            stream=True
        )
        
        assistent_replay = ""
        
        for chunk in response:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta.content or ""
            assistent_replay += delta
            print(delta, end="", flush=True)
        
        print("\n")
        history.append({"role": "assistant", "content": assistent_replay})
        prompt = input("Enter your prompt or type 'quit' to exit: ")
    
    print("Goodbye!")
    print("==== Stream ended ====")
    import json
    print("Full history sent on last call:")
    print(json.dumps(history, indent=2))


# ===========================================================
# TASK 5 — Persona Bot
# ===========================================================
# Create a chatbot with a custom persona using a system prompt.
# Ideas: a chef, a doctor, a Shakespearean actor, a rapper.
# User talks to it in a loop.
#
# Hint: Set "role": "system" with a creative persona description.
#       See 04_parameters.py pirate example.

def task5():
    print("=== TASK 5: Persona Bot ===")
    persona = "Talk me in the style of Ghalib with roman urdu"  # change this!
    history = [{"role": "system", "content": persona}]
    print(f"Persona: {persona}\nType 'quit' to exit.\n")
    # YOUR CODE HERE
    prompt = input("Enter Your Prompt: ")
    while prompt.lower() != "quit":
        history.append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model=MODEL,
            messages=history,
            stream=True
        )

        assistent_replay = ""

        for chunk in response:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta.content or ""
            assistent_replay += delta
            print(delta, end="", flush=True)

        print("\n")
        history.append({"role": "assistant", "content": assistent_replay})
        prompt = input("Enter your prompt or type 'quit' to exit: ")
        
    print("Goodbye!")
    print("==== Stream ended ====")
    import json
    print("Full history sent on last call:")
    print(json.dumps(history, indent=2))
    



# ===========================================================
# TASK 6 — Language Translator
# ===========================================================
# Ask the user to type any English sentence.
# Translate it to Urdu using the model.
# Print the translation.
# Bonus: let the user pick the target language.
#
# Hint: Use system prompt to set translator role.

def task6():
    print("=== TASK 6: Language Translator ===")
    # YOUR CODE HERE
    target_language = input("Enter the target language (e.g., Urdu, Spanish, French): ")
    history = [{"role": "system", "content": f"You are a translator. Translate English sentences to {target_language}."}]
    
    print("========= Translator Bot =========")
    print(f"Translator to {target_language}. Type 'quit' to exit.\n")
    
    prompt = input("Enter an English sentence to translate: ")
    while prompt.lower() != "quit":
        history.append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model=MODEL,
            messages=history,
            stream=True
        )

        translation = ""

        for chunk in response:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta.content or ""
            translation += delta
            print(delta, end="", flush=True)

        print("\n")
        history.append({"role": "assistant", "content": translation})
        prompt = input("Enter another English sentence to translate or type 'quit' to exit: ")
    



# ===========================================================
# TASK 7 — Temperature Experiment
# ===========================================================
# Send the SAME prompt to the model 3 times with different temperatures:
#   0.0, 0.7, 1.5
# Print all 3 responses and compare them.
# Notice: low temp = consistent, high temp = creative/random.
#
# Hint: See 04_parameters.py temperature section.

def task7():
    print("=== TASK 7: Temperature Experiment ===")
    prompt = "Write a one-sentence motivational quote."
    temperatures = [0.0, 0.7, 1.5]
    # YOUR CODE HERE
    for temp in temperatures:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=temp
        )
        print(f"\nTemperature: {temp}")
        print("Response:", response.choices[0].message.content)


# ===========================================================
# TASK 8 — Token Counter
# ===========================================================
# Ask the model 3 different questions (short, medium, long prompt).
# After each call, print how many tokens were used.
# Observe: longer prompts = more prompt_tokens consumed.
#
# Hint: response.usage.prompt_tokens, response.usage.completion_tokens

def task8():
    print("=== TASK 8: Token Counter ===")
    questions = [
        "Hi.",
        "Explain what Python is in 2 sentences.",
        "Write a detailed explanation of how the internet works, including DNS, TCP/IP, HTTP, and servers.",
    ]
    # YOUR CODE HERE
    for question in questions:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": question}],
        )
        print(f"\nQuestion: {question}")
        print("Response:", response.choices[0].message.content)
        print("Token usage:", response.usage)

        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Completion tokens:", response.usage.completion_tokens)

# ===========================================================
# Run one task at a time — comment/uncomment as needed
# ===========================================================

# task1()
# task2()
# task3()
# task4()
task5()
# task6()
# task7()
# task8()