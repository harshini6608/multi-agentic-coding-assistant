
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# STEP 1: Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# STEP 2: Create Gemini client
client = genai.Client(api_key=api_key)

# STEP 3: Define coding modes
modes = {
    "1": "Generate correct and readable code. Explain it and show output.",
    "2": "Explain the provided code line by line in simple language.",
    "3": "Debug the provided code. Identify errors and provide corrected code.",
    "4": "Review the code for quality, efficiency, readability and improvements."
}

# STEP 4: Display menu
print("===== AI CODING ASSISTANT =====")
print("1. Generate Code")
print("2. Explain Code")
print("3. Debug Code")
print("4. Review Code")

choice = input("\nSelect your mode (1-4): ")

if choice not in modes:
    print("Invalid choice!")
    raise SystemExit

# STEP 5: Create chat session
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are an expert AI Coding Assistant. "
            + modes[choice]
            + " Use beginner-friendly explanations."
        )
    )
)

print("\nMode selected successfully!")
print("Type 'exit' to quit.")

# STEP 6: Start conversation
while True:

    user_prompt = input("\nYou: ")

    if user_prompt.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    try:
        response = chat.send_message(user_prompt)

        print("\nAssistant:")
        print(response.text)

    except Exception as e:
        print("\nSomething went wrong!")
        print("Error:", e)
