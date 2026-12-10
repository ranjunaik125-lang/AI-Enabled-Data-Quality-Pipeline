import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("data/customers.csv")

# Count original records
print("Before Cleaning:", len(df))

# Remove duplicate records
cleaned_df = df.drop_duplicates().copy()

print("After Cleaning:", len(cleaned_df))
print("Duplicates Removed:", len(df) - len(cleaned_df))

# Identify invalid ages
invalid_age_mask = (
    (cleaned_df["age"] < 0) |
    (cleaned_df["age"] > 120)
)

# Handle invalid ages
invalid_age_count = invalid_age_mask.sum()
cleaned_df.loc[invalid_age_mask, "age"] = np.nan

print("\nInvalid Ages Handled:", invalid_age_count)

# Define email format
email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

# Identify invalid emails
invalid_email_mask = (
    cleaned_df["email"].notna() &
    ~cleaned_df["email"].str.match(email_pattern, na=False)
)

# Handle invalid emails
invalid_email_count = invalid_email_mask.sum()
cleaned_df.loc[invalid_email_mask, "email"] = np.nan

print("Invalid Emails Handled:", invalid_email_count)

# Identify negative salaries
invalid_salary_mask = cleaned_df["salary"] < 0

# Handle negative salaries
invalid_salary_count = invalid_salary_mask.sum()
cleaned_df.loc[invalid_salary_mask, "salary"] = np.nan

print("Invalid Salaries Handled:", invalid_salary_count)

# Define known city spelling corrections
city_corrections = {
    "Banglore": "Bangalore",
    "Manglore": "Mangalore",
    "Mumbi": "Mumbai",
    "Chenai": "Chennai",
    "Dehli": "Delhi"
}

# Count incorrect city names
city_error_count = cleaned_df["city"].isin(
    city_corrections.keys()
).sum()

# Correct city spelling mistakes
cleaned_df["city"] = cleaned_df["city"].replace(
    city_corrections
)

print("City Names Corrected:", city_error_count)

# Identify records containing missing values
missing_mask = cleaned_df.isnull().any(axis=1)

# Create review status column
cleaned_df["review_status"] = np.where(
    missing_mask,
    "Needs Review",
    "Complete"
)

# Display remaining missing values
print("\nRemaining Missing Values:")
print(cleaned_df.isnull().sum())

# Display review summary
print("\nReview Summary:")
print(cleaned_df["review_status"].value_counts())

# Display cleaned dataset
print("\nCleaned Dataset:")
print(cleaned_df.to_string(index=False))

# Save cleaned dataset
output_path = "data/cleaned_customers.csv"

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File Location:", output_path)
