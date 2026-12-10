import pandas as pd
from cleaning_engine import clean_dataset

# Load original customer dataset
df = pd.read_csv("data/customers.csv")

# Execute cleaning engine
cleaned_df, summary = clean_dataset(df)

# Display cleaning summary
print("AUTOMATIC DATA CLEANING RESULTS")
print("--------------------------------")

for key, value in summary.items():
    print(f"{key}: {value}")

# Display cleaned dataset
print("\nCLEANED DATASET")
print("--------------------------------")
print(cleaned_df.to_string(index=False))
