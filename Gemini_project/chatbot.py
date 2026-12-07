
from dotenv import load_dotenv
from google import genai
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# print("AI Chatbot started!")
print("Welcome to Nisha AI!")
print("Type 'exit' to stop the chatbot.\n")

# Chat loop
while True:

    # Get user message
    user_message = input("You: ")

    # Ignore empty messages
    if not user_message.strip():
        continue

    # Stop chatbot
    # if user_message.lower() == "exit":
    if user_message.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye!")
    

    try:
        # Send message to AI
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_message
        )

        # Display AI response
        print("AI:", response.text)

    except Exception as e:
        print("Something went wrong:", e)

