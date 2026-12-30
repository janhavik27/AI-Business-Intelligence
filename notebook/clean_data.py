import pandas as pd

df = pd.read_csv("data/SampleSuperstore.csv")

# Show the rows marked as duplicates
duplicates = df[df.duplicated()]
print(duplicates.to_string(index=False))

# Remove exact duplicate rows
cleaned = df.drop_duplicates()

print("\nRows before:", len(df))
print("Rows after:", len(cleaned))
print("Rows removed:", len(df) - len(cleaned))

# Save a separate copy
cleaned.to_csv("data/Superstore_cleaned.csv", index=False)