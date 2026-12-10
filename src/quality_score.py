import pandas as pd

# Load both datasets
original_df = pd.read_csv("data/customers.csv")
cleaned_df = pd.read_csv("data/cleaned_customers.csv")

# Select original columns for fair comparison
cleaned_df = cleaned_df[original_df.columns]

def calculate_quality(df):

    # Completeness
    total_cells = df.size
    missing_cells = df.isnull().sum().sum()

    completeness = (
        (total_cells - missing_cells) / total_cells
    ) * 100

    # Uniqueness
    total_records = len(df)
    duplicates = df.duplicated().sum()

    uniqueness = (
        (total_records - duplicates) / total_records
    ) * 100

    # Invalid ages
    invalid_ages = (
        (df["age"] < 0) |
        (df["age"] > 120)
    ).sum()

    # Invalid emails
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    invalid_emails = (
        df["email"].notna() &
        ~df["email"].str.match(email_pattern, na=False)
    ).sum()

    # Invalid salaries
    invalid_salaries = (df["salary"] < 0).sum()

    # Valid cities
    valid_cities = [
        "Bangalore",
        "Mumbai",
        "Mangalore",
        "Udupi",
        "Mysore",
        "Chennai",
        "Delhi"
    ]

    invalid_cities = (
        df["city"].notna() &
        ~df["city"].isin(valid_cities)
    ).sum()

    # Validity score
    invalid_values = (
        invalid_ages +
        invalid_emails +
        invalid_salaries +
        invalid_cities
    )

    checked_columns = ["age", "email", "salary", "city"]

    checked_values = df[checked_columns].notna().sum().sum()

    validity = (
        (checked_values - invalid_values) / checked_values
    ) * 100

    # Overall score
    overall = (completeness + uniqueness + validity) / 3

    return {
        "Completeness": completeness,
        "Uniqueness": uniqueness,
        "Validity": validity,
        "Overall Quality": overall
    }

# Calculate scores
before = calculate_quality(original_df)
after = calculate_quality(cleaned_df)

# Display comparison
print("DATA QUALITY COMPARISON")
print("--------------------------------")

for metric in before:
    print(f"\n{metric}:")
    print(f"Before Cleaning: {before[metric]:.2f}%")
    print(f"After Cleaning: {after[metric]:.2f}%")

# Calculate improvement
improvement = after["Overall Quality"] - before["Overall Quality"]

print("\n--------------------------------")
print(f"Overall Improvement: {improvement:.2f} percentage points")

# Generate data quality report
report_df = pd.DataFrame({
    "Metric": list(before.keys()),
    "Before Cleaning (%)": list(before.values()),
    "After Cleaning (%)": list(after.values()),
    "Change (percentage points)": [
        after[metric] - before[metric]
        for metric in before
    ]
})

# Round values to two decimal places
report_df = report_df.round(2)

# Save report
report_path = "reports/quality_report.csv"
report_df.to_csv(report_path, index=False)

print("\nQuality report generated successfully!")
print("Report Location:", report_path)
