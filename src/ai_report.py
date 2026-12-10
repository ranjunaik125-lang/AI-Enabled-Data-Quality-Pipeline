import os
import pandas as pd
from pathlib import Path
from datetime import datetime
from google import genai
from dotenv import load_dotenv

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load Gemini API key
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

# Connect to Gemini AI
client = genai.Client(api_key=api_key)

# Load data quality report
report = pd.read_csv(
    BASE_DIR / "reports/quality_report.csv"
)

# Convert report into text
report_text = report.to_string(index=False)

# Create AI prompt
prompt = f"""
You are a professional data quality analyst.

Analyse the following quality report:

{report_text}

Generate a professional report containing:

1. Executive Summary
2. Data Quality Assessment
3. Improvements After Cleaning
4. Remaining Data Quality Problems
5. Recommendations
6. Conclusion

Use simple English and Markdown formatting.
Do not invent missing information.
Explain that validity does not guarantee accuracy.
"""

print("Generating AI quality report...")

# Generate AI response
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

if not response.text:
    raise RuntimeError("Gemini returned an empty report")

# Define report file location
report_path = BASE_DIR / "reports/ai_quality_report.md"

# Get current date and time
generated_time = datetime.now().strftime(
    "%d-%m-%Y %H:%M:%S"
)

# Save AI-generated report
with open(report_path, "w", encoding="utf-8") as file:
    file.write("# AI-Enabled Data Quality Report\n\n")
    file.write(f"Generated on: {generated_time}\n\n")
    file.write(response.text)

print("\nAI Quality Report Generated Successfully!")
print("Report Location:", report_path)
