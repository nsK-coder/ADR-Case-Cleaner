# ADR Case Cleaner - cleans messy ADR reports
# Run it with: python clean_adr.py
# It reads adr_reports_messy.csv and saves adr_cleaned.csv

import pandas as pd

# Step 1: read the messy file
df = pd.read_csv("adr_reports_messy.csv")
print("Rows at start:", len(df))

# Step 2: fix drug names - remove extra spaces, first letter capital
# "amoxicillin" and "IBUPROFEN" become "Amoxicillin" and "Ibuprofen"
df["drug"] = df["drug"].str.strip().str.title()

# Step 3: remove duplicate rows (same drug, age, event and seriousness)
df = df.drop_duplicates()
print("Rows after removing duplicates:", len(df))

# Step 4: fill missing ages with the median age
median_age = df["age"].median()
df["age"] = df["age"].fillna(median_age)
print("Median age used for missing values:", median_age)
print("Missing ages left:", int(df["age"].isna().sum()))

# Step 5: add an age group column (Older = 45 or above, Young = below 45)
df["age_group"] = df["age"].apply(lambda age: "Older" if age >= 45 else "Young")

# Step 6: save the clean file
df.to_csv("adr_cleaned.csv", index=False)
print("Saved adr_cleaned.csv with", len(df), "rows")

# Step 7: small summary of the clean data
print("\nReports per drug:")
print(df["drug"].value_counts())
print("\nSerious reports per drug:")
print(df[df["serious"] == "Yes"]["drug"].value_counts())
print("\nMost common adverse event:")
print(df["adverse_event"].value_counts().head(1))
print("\nAge groups:")
print(df["age_group"].value_counts())
