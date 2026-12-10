import os
import json
from pathlib import Path
from google import genai
from dotenv import load_dotenv

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


# Reusable AI analysis function
def generate_ai_analysis(summary):

    # Retrieve Gemini API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found")

    # Connect to Gemini AI
    client = genai.Client(api_key=api_key)

    # Convert cleaning summary into text
    summary_text = json.dumps(summary, indent=2)

    # Create AI prompt
    prompt = f"""
    You are a professional data quality analyst.

    Analyse the following data cleaning summary:

    {summary_text}

    Provide the following information:

    1. Overall Data Quality Assessment
    2. Detected Data Quality Problems
    3. Cleaning Actions Performed
    4. Remaining Data Quality Issues
    5. Recommendations for Improvement
    6. Conclusion

    Explain in simple English.
    Do not invent missing customer information.
    Do not claim that missing values were recovered.
    Use only the provided statistics.
    """

    # Generate AI response
    response = client.models.generate_content(
        model=os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        ),
        contents=prompt
    )

    # Validate AI response
    if not response.text:
        raise RuntimeError("Gemini returned an empty response")

    # Return AI analysis
    return response.text
