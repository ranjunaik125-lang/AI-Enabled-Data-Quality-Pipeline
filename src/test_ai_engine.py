import pandas as pd
from src.cleaning_engine import clean_dataset
from src.ai_engine import generate_ai_analysis

# Load original customer dataset
df = pd.read_csv("data/customers.csv")

# Execute automatic data cleaning
cleaned_df, summary = clean_dataset(df)

# Display cleaning summary
print("DATA CLEANING SUMMARY")
print("--------------------------------")

for key, value in summary.items():
    print(f"{key}: {value}")

# Generate AI analysis
print("\nGenerating AI analysis...")

analysis = generate_ai_analysis(summary)

# Display AI results
print("\nAI DATA QUALITY ANALYSIS")
print("--------------------------------")
print(analysis)
