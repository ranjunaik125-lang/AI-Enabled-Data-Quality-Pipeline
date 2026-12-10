import pandas as pd
import numpy as np

# Required customer dataset columns
REQUIRED_COLUMNS = [
    "customer_id", "name", "age",
    "email", "city", "salary"
]

# Reference city names
VALID_CITIES = [
    "Bangalore", "Mumbai", "Mangalore",
    "Udupi", "Mysore", "Chennai", "Delhi"
]

# Known spelling corrections
CITY_CORRECTIONS = {
    "Banglore": "Bangalore",
    "Manglore": "Mangalore",
    "Mumbi": "Mumbai",
    "Chenai": "Chennai",
    "Dehli": "Delhi"
}


def clean_dataset(df):

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Create a copy and remove duplicates
    original_records = len(df)
    cleaned_df = df.drop_duplicates().copy()

    duplicates_removed = original_records - len(cleaned_df)

    # Treat empty text as missing values
    cleaned_df = cleaned_df.replace(
        r"^\s*$", np.nan, regex=True
    )

    # Handle invalid ages
    ages = pd.to_numeric(
        cleaned_df["age"], errors="coerce"
    )

    invalid_age_mask = (
        cleaned_df["age"].notna() &
        ~(ages.between(0, 120) & ages.mod(1).eq(0))
    )

    invalid_ages = int(invalid_age_mask.sum())

    cleaned_df["age"] = ages.mask(invalid_age_mask)

    # Handle invalid emails
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    invalid_email_mask = (
        cleaned_df["email"].notna() &
        ~cleaned_df["email"].astype("string").str.match(
            email_pattern, na=False
        )
    )

    invalid_emails = int(invalid_email_mask.sum())

    cleaned_df.loc[invalid_email_mask, "email"] = np.nan

    # Handle invalid salaries
    salaries = pd.to_numeric(
        cleaned_df["salary"], errors="coerce"
    )

    invalid_salary_mask = (
        cleaned_df["salary"].notna() &
        ((salaries < 0) | ~np.isfinite(salaries))
    )

    invalid_salaries = int(invalid_salary_mask.sum())

    cleaned_df["salary"] = salaries.mask(
        invalid_salary_mask
    )

    # Correct known city spelling mistakes
    cities_corrected = int(
        cleaned_df["city"].isin(CITY_CORRECTIONS).sum()
    )

    cleaned_df["city"] = cleaned_df["city"].replace(
        CITY_CORRECTIONS
    )

    # Identify records requiring human review
    missing_mask = cleaned_df[
        REQUIRED_COLUMNS
    ].isnull().any(axis=1)

    unfamiliar_city_mask = (
        cleaned_df["city"].notna() &
        ~cleaned_df["city"].isin(VALID_CITIES)
    )

    conflicting_id_mask = cleaned_df[
        "customer_id"
    ].duplicated(keep=False)

    review_mask = (
        missing_mask |
        unfamiliar_city_mask |
        conflicting_id_mask
    )

    cleaned_df["review_status"] = np.where(
        review_mask,
        "Needs Review",
        "Complete"
    )

    # Generate cleaning summary
    summary = {
        "original_records": original_records,
        "cleaned_records": len(cleaned_df),
        "duplicates_removed": duplicates_removed,
        "invalid_ages_handled": invalid_ages,
        "invalid_emails_handled": invalid_emails,
        "invalid_salaries_handled": invalid_salaries,
        "cities_corrected": cities_corrected,
        "remaining_missing_values": int(
            cleaned_df[REQUIRED_COLUMNS].isnull().sum().sum()
        ),
        "complete_records": int(
            (cleaned_df["review_status"] == "Complete").sum()
        ),
        "records_needing_review": int(
            (cleaned_df["review_status"] == "Needs Review").sum()
        )
    }

    return cleaned_df, summary
