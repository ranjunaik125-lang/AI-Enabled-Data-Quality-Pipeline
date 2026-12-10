import pandas as pd

# Load customer dataset
df = pd.read_csv("data/customers.csv")

# Detect missing values
print("Missing Values:")
print(df.isnull().sum())

# Detect duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Detect invalid ages
invalid_ages = df[(df["age"] < 0) | (df["age"] > 120)]

print("\nInvalid Ages:")
print(invalid_ages[["customer_id", "name", "age"]])
print("Total Invalid Ages:", len(invalid_ages))

# Detect invalid email addresses
email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

invalid_emails = df[
    df["email"].notna() &
    ~df["email"].str.match(email_pattern, na=False)
]

print("\nInvalid Emails:")
print(invalid_emails[["customer_id", "name", "email"]])
print("Total Invalid Emails:", len(invalid_emails))

# Detect negative salaries
invalid_salaries = df[df["salary"] < 0]

print("\nInvalid Salaries:")
print(invalid_salaries[["customer_id", "name", "salary"]])
print("Total Invalid Salaries:", len(invalid_salaries))

# Define valid cities
valid_cities = [
    "Bangalore",
    "Mumbai",
    "Mangalore",
    "Udupi",
    "Mysore",
    "Chennai",
    "Delhi"
]

# Detect inconsistent city names
invalid_cities = df[
    df["city"].notna() &
    ~df["city"].isin(valid_cities)
]

print("\nInvalid Cities:")
print(invalid_cities[["customer_id", "name", "city"]])
print("Total Invalid Cities:", len(invalid_cities))
