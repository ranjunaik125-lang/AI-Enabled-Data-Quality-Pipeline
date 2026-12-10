import os
from google import genai
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Check whether API key exists
if not api_key:
    raise ValueError("API key not found in .env file")

print("API key loaded successfully!")

# Connect to Gemini AI
client = genai.Client(api_key=api_key)

# Test connection and list available models
models = list(client.models.list())

print("Gemini AI connected successfully!")

print("\nAvailable Models:")

for model in models:
    print(model.name)

