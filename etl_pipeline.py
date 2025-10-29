import os
import glob
import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime
from config import DB_CONFIG

def extract_data(folder_path = "data/raw/"):
    csv_files = glob.glob(os.path.join(folder_path,"*.csv"))
    print("Found files:", csv_files)

    if not csv_files:
        raise FileNotFoundError("No CSV files found in data/raw")
    
    df = pd.concat((pd.read_csv(f) for f in csv_files),ignore_index = True)
    print(f"extracted {len(df)} rows from {len(csv_files)} CSV Files")
    print("Columns in DataFrame:", df.columns)
    return df

def transform_data(df):
   
    df.dropna(inplace=True)
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['total_amount'] = df['quantity'] * df['price']
    df.drop_duplicates(inplace=True)
    print("✅ Transformed data — handled nulls, duplicates, and added total_amount.")
    return df

def load_data(df):
    """Load data into PostgreSQL."""
    conn_str = (
        f"postgresql+psycopg2://{DB_CONFIG['username']}:{DB_CONFIG['password']}"
        f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    )
    engine = create_engine(conn_str)
    df.to_sql("sales_data", engine, if_exists="append", index=False)
    print("✅ Data successfully loaded into PostgreSQL database.")

def main():
    print(f"\n🚀 ETL Pipeline started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    df_raw = extract_data()
    df_clean = transform_data(df_raw)
    load_data(df_clean)
    print(f"\n🎉 ETL Pipeline completed successfully!\n")

if __name__ == "__main__":
    main()