import speech_recognition as sr
import pyttsx3
from openai import OpenAI
from dotenv import load_dotenv
import os

# ================================
# Load API Key
# ================================
load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# ================================
# Text-to-Speech Engine
# ================================
engine = pyttsx3.init()
engine.setProperty("rate", 175)

# ================================
# Chat Memory
# ================================
messages = [
    {
        "role": "system",
        "content": "You are Neha AI Voice Assistant."
    }
]

# ================================
# Speak Function
# ================================
def speak(text):
    print("\nBot:", text)
    engine.say(text)
    engine.runAndWait()

# ================================
# Listen Function (FIXED + STABLE)
# ================================
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Listening... Speak now")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(
                source,
                timeout=6,
                phrase_time_limit=8
            )

            text = recognizer.recognize_google(audio)
            print("You:", text)
            return text.lower()

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""

        except sr.UnknownValueError:
            print("❌ Could not understand audio.")
            return ""

        except Exception as e:
            print("Mic Error:", e)
            return ""

# ================================
# Welcome Message
# ================================
speak("Hello! I am your AI Voice Assistant.")

# ================================
# Main Loop
# ================================
while True:

    user = listen()

    if user == "":
        continue

    # Exit command
    if "exit" in user or "bye" in user:
        speak("Goodbye!")
        break

    # Store user message
    messages.append({
        "role": "user",
        "content": user
    })

    try:
        # AI response
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=messages
        )

        bot_reply = response.choices[0].message.content

        # Store bot reply
        messages.append({
            "role": "assistant",
            "content": bot_reply
        })

        speak(bot_reply)

    except Exception as e:
        print("OpenAI Error:", e)
        speak("Sorry, I had an error processing that.")