
from dotenv import load_dotenv
from google import genai
from pathlib import Path
import os

# Find .env in the same folder
env_path = Path(__file__).parent / ".env"

print("Checking .env file...")
print("File exists:", env_path.exists())

# Load the .env file
loaded = load_dotenv(dotenv_path=env_path, override=True)

print("Dotenv loaded:", loaded)

# Read API key
api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", bool(api_key))

if not api_key:
    raise ValueError("API key not found! Check .env file.")

# Create Gemini client
client = genai.Client(api_key=api_key)

# print("Gemini client created successfully!")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
contents="Explain Python dictionaries with a practical example."
)

print("\nGemini Response:")
print(response.text)