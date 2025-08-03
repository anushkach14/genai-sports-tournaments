import os
import pandas as pd

# Folder where sport-specific CSVs are stored
input_folder = "tournament_csvs"
output_file = "all_tournaments.csv"

# Store all sport dataframes
all_data = []

# Go through each CSV file
for filename in os.listdir(input_folder):
    if filename.endswith(".csv"):
        sport = filename.replace("_tournaments.csv", "").replace("_", " ").title()
        filepath = os.path.join(input_folder, filename)
        df = pd.read_csv(filepath)
        df.insert(0, "Sport", sport)
        all_data.append(df)

# Combine all into one
if all_data:
    combined = pd.concat(all_data, ignore_index=True)
    combined.to_csv(output_file, index=False)
    print(f"✅ Combined CSV created: {output_file}")
else:
    print("⚠️ No CSV files found in the folder.")
