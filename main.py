import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found!")

client = Groq(api_key=api_key)

active_model = None

print("Fetching available models from Groq...")

try:
    available_models = [m.id for m in client.models.list().data]
    print(f"Available models: {available_models}")

except Exception as e:
    print(f"Failed to fetch models: {e}")
    available_models = []

candidate_models = available_models + [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "gemma2-9b-it"
]

for model in dict.fromkeys(candidate_models):
    try:
        client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "ping"}],
            max_tokens=10
        )

        active_model = model
        print(f"Using model: {active_model}")
        break

    except Exception as e:
        print(f"Model {model} failed: {e}")

if not active_model:
    raise RuntimeError("No available models found!")

messages = [
    {
        "role": "system",
        "content": "You are a helpful, friendly assistant."
    }
]

print("\n=== Groq Chatbot Terminal ===")
print("Type 'exit' or 'quit' to end the chat.\n")

while True:

    try:
        user_input = input("You: ")

    except KeyboardInterrupt:
        print("\nGoodbye!")
        break

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    if not user_input.strip():
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        completion = client.chat.completions.create(
            model=active_model,
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        response = completion.choices[0].message.content

        print(f"\nAI: {response}\n")

        messages.append({
            "role": "assistant",
            "content": response
        })

    except Exception as e:
        print(f"\nError: {e}\n")