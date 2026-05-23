import customtkinter as ctk
from openai import OpenAI
from dotenv import load_dotenv
import os

# ====================================
# Load API Key from .env
# ====================================
load_dotenv()

# ====================================
# OpenRouter Client
# ====================================
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# ====================================
# Chat Memory
# ====================================
messages = [
    {
        "role": "system",
        "content": "You are Neha AI Bot, a friendly AI assistant."
    }
]

# ====================================
# Window Setup
# ====================================
app = ctk.CTk()

app.title("Neha AI Chatbot")
app.geometry("700x600")

# Dark Theme
ctk.set_appearance_mode("dark")

# ====================================
# Chat Box
# ====================================
chat_box = ctk.CTkTextbox(
    app,
    width=650,
    height=450,
    font=("Arial", 16)
)

chat_box.pack(pady=20)

# ====================================
# User Input
# ====================================
user_input = ctk.CTkEntry(
    app,
    width=500,
    height=40,
    font=("Arial", 16),
    placeholder_text="Type your message..."
)

user_input.pack(pady=10)

# ====================================
# Send Message Function
# ====================================
def send_message():

    # Get user message
    message = user_input.get()

    # Stop empty messages
    if message.strip() == "":
        return

    # Show user message
    chat_box.insert("end", f"You: {message}\n\n")

    # Store user message
    messages.append(
        {
            "role": "user",
            "content": message
        }
    )

    try:

        # AI Response
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=messages
        )

        # Extract reply
        bot_reply = response.choices[0].message.content

        # Show bot reply
        chat_box.insert("end", f"Bot: {bot_reply}\n\n")

        # Store bot reply
        messages.append(
            {
                "role": "assistant",
                "content": bot_reply
            }
        )

    except Exception as e:

        chat_box.insert("end", f"Error: {e}\n\n")

    # Clear input box
    user_input.delete(0, "end")

# ====================================
# Send Button
# ====================================
send_button = ctk.CTkButton(
    app,
    text="Send",
    command=send_message,
    width=120,
    height=40,
    font=("Arial", 16)
)

send_button.pack(pady=10)

# ====================================
# Press Enter to Send Message
# ====================================
app.bind("<Return>", lambda event: send_message())

# ====================================
# Run App
# ====================================
app.mainloop()