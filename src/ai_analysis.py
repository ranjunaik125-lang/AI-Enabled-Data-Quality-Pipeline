import os
import pandas as pd
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

# Connect to Gemini AI
client = genai.Client(api_key=api_key)

# Load data quality report
report = pd.read_csv("reports/quality_report.csv")

# Convert report into text
report_text = report.to_string(index=False)

# Create AI prompt
prompt = f"""
You are a professional data quality analyst.

Analyse the following data quality report:

{report_text}

Provide:
1. Overall data quality assessment
2. Improvements after cleaning
3. Remaining data quality problems
4. Recommendations for further improvement

Explain in simple English.
Do not invent missing information.
"""

print("Analysing data quality using Gemini AI...")

# Generate AI response
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

# Display AI analysis
print("\nAI DATA QUALITY ANALYSIS")
print("--------------------------------")
print(response.text)
