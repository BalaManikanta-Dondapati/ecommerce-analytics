import pandas as pd
from pathlib import Path

# Path to your dataset
path = Path("data/raw/online_retail_II.xlsx")

# Check if file exists
print("File exists:", path.exists())

# If file exists, load and inspect
if path.exists():
    df = pd.read_excel(path, sheet_name=0)
    print("Rows, Columns:", df.shape)
    print("First 5 rows:")
    print(df.head())
    print("Columns:", df.columns.tolist())
