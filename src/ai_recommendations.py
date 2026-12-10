import os
import pandas as pd
from google import genai
from dotenv import load_dotenv

# Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

# Connect to Gemini AI
client = genai.Client(api_key=api_key)

# Load original dataset
df = pd.read_csv("data/customers.csv")

# Define reference city names
valid_cities = [
    "Bangalore",
    "Mumbai",
    "Mangalore",
    "Udupi",
    "Mysore",
    "Chennai",
    "Delhi"
]

# Detect unfamiliar city names
invalid_cities = df[
    df["city"].notna() &
    ~df["city"].isin(valid_cities)
]["city"].unique().tolist()

print("Flagged Cities:", invalid_cities)

if invalid_cities:

    # Create AI prompt
    prompt = f"""
    You are a data quality expert.

    Analyse these city names:
    {invalid_cities}

    Reference city names:
    {valid_cities}

    Provide:
    1. Original city name
    2. Suggested correct spelling
    3. Reason for correction

    If uncertain, recommend human review.
    Do not invent information.
    """

    print("\nGenerating AI recommendations...")

    # Generate AI response
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("\nAI CORRECTION RECOMMENDATIONS")
    print("--------------------------------")
    print(response.text)

else:
    print("No city names require review.")
