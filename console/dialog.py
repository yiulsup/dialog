#!/usr/bin/env python3

import requests

OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ollama(user_text):
    prompt = f"""
You are a helpful assistant.
The user's name is Kevin.
Answer shortly and naturally.

User:
{user_text}

Assistant:
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json().get("response", "").strip()


def main():
    print("Console Ollama Assistant Started")
    print(f"MODEL: {OLLAMA_MODEL}")
    print("Type your message and press ENTER.")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() in ["exit", "quit"]:
            print("Assistant stopped.")
            break

        if not user_text:
            continue

        reply = ask_ollama(user_text)

        if not reply:
            reply = "Sorry, I could not generate a response."

        print(f"Assistant: {reply}\n")


if __name__ == "__main__":
    main()