import pandas as pd


def transform_data(df):

    print("Cleaning taxi data...")

    df = df.copy()

    df = df.dropna(
        subset=[
            "tpep_pickup_datetime",
            "tpep_dropoff_datetime",
            "trip_distance",
            "fare_amount"
        ]
    )

    df = df[
        (df["trip_distance"] > 0) &
        (df["fare_amount"] >= 0)
    ]

    df["trip_duration_minutes"] = (
        pd.to_datetime(df["tpep_dropoff_datetime"]) -
        pd.to_datetime(df["tpep_pickup_datetime"])
    ).dt.total_seconds() / 60

    df = df[
        (df["trip_duration_minutes"] > 0) &
        (df["trip_duration_minutes"] <= 1440)
    ]

    print(f"Cleaned records: {len(df)}")

    return df