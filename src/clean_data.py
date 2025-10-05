import pandas as pd
from pathlib import Path

# Paths
RAW_PATH = Path("data/raw/online_retail_II.xlsx")   # <-- match your dataset filename
PROCESSED_PATH = Path("data/processed/cleaned_retail.parquet")

def main():
    # Load dataset
    df = pd.read_excel(RAW_PATH, sheet_name=0, engine='openpyxl')
    print("Raw data shape:", df.shape)

    # Standardize column names
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    # Convert InvoiceDate to datetime
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

    # Drop duplicates
    df = df.drop_duplicates()

    # Remove cancellations (Invoice starting with 'C') & negative quantities & negative prices
    df = df[~df['Invoice'].astype(str).str.startswith('C')]
    df = df[df['Quantity'] > 0]
    df = df[df['Price'] > 0]

    # Drop rows without Customer_ID
    df = df.dropna(subset=['Customer_ID'])

    # Create Revenue column
    df['Revenue'] = df['Quantity'] * df['Price']

    # Force problematic columns to string to avoid Parquet/pyarrow errors
    df['StockCode'] = df['StockCode'].astype(str)
    df['Invoice'] = df['Invoice'].astype(str)
    df['Customer_ID'] = df['Customer_ID'].astype(str)

    # Save cleaned data
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(PROCESSED_PATH, index=False)

    print("Cleaned data shape:", df.shape)
    print("Saved cleaned data to:", PROCESSED_PATH)

if __name__ == "__main__":
    main()
