from openai import OpenAI
from dotenv import load_dotenv
import os

# ================================
# Load API Key from .env file
# ================================
load_dotenv()

# ================================
# OpenRouter Client
# ================================
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# ================================
# Chat Memory
# ================================
messages = [
    {
        "role": "system",
        "content": (
            "You are Neha AI Bot, a friendly, smart, and helpful AI assistant."
        )
    }
]

# ================================
# Welcome Message
# ================================
print("🤖 Neha AI Bot Started!")
print("Type 'exit' to quit.\n")

# ================================
# Main Chat Loop
# ================================
while True:

    # User Input
    user = input("You: ")

    # Exit Condition
    if user.lower() == "exit":
        print("\nBot: Goodbye 👋")
        break

    # Store User Message
    messages.append(
        {
            "role": "user",
            "content": user
        }
    )

    try:

        # AI Response
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=messages
        )

        # Extract Bot Reply
        bot_reply = response.choices[0].message.content

        # Print Bot Reply
        print("\nBot:", bot_reply)

        # Store Bot Reply in Memory
        messages.append(
            {
                "role": "assistant",
                "content": bot_reply
            }
        )

    # Error Handling
    except Exception as e:
        print("\nError:", e)