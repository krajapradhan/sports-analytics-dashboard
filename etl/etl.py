import pandas as pd
import os

# Get project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Build correct file paths
input_file = os.path.join(BASE_DIR, "data", "matches.csv")
output_file = os.path.join(BASE_DIR, "data", "clean_matches.csv")

# Load data
df = pd.read_csv(input_file)

# Clean data
df.dropna(inplace=True)

# Convert date
df["match_date"] = pd.to_datetime(df["match_date"])

# Save cleaned data
df.to_csv(output_file, index=False)

print("ETL Process Completed Successfully")