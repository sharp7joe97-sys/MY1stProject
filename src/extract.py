import pandas as pd
from pathlib import Path

DATA_URL = (
    "https://d37ci6vzurychx.cloudfront.net/"
    "trip-data/yellow_tripdata_2025-01.parquet"
)

RAW_DIR = Path("data/raw")


def extract_data():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    output_file = RAW_DIR / "yellow_taxi.parquet"

    print("Downloading NYC taxi dataset...")

    df = pd.read_parquet(DATA_URL)

    # Keep a manageable sample for development
    df = df.head(10000)

    df.to_parquet(output_file, index=False)

    print(f"Downloaded {len(df)} records.")

    return df


if __name__ == "__main__":
    extract_data()