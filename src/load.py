import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path


def load_data(df):

    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    engine = create_engine(
        "sqlite:///data/processed/taxi_warehouse.db"
    )

    df.to_sql(
        "taxi_trips",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data successfully loaded into warehouse.")

    return True