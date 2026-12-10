import pandas as pd

# Load the CSV dataset
df = pd.read_csv("data/customers.csv")

# Display the dataset
print("Customer Dataset:")
print(df)

# Display dataset size
print("Total Records:", df.shape[0])
print("Total Columns:", df.shape[1])

