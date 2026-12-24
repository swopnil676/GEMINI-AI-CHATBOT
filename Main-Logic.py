# python -m pip install -U google-genai
# python -m pip show google-genai

import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Access API key from .env
API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.8-flash"

# Check API key
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

# Create chat session
chat = client.chats.create(model=MODEL_NAME)

print("Gemini Chatbot is ready!")
print("Type 'exit', 'quit' or 'bye' to stop.\n")

while True:
    message = input("You: ")

    if message.lower() in ["exit", "quit", "bye"]:
        print("Gemini: Goodbye!")
        break

    try:
        response = chat.send_message(message)

        print("Gemini:", response.text)

    except Exception as err:
        print("Error:", err)
