import pandas as pd
from src.transform import transform_data


def test_transform_removes_invalid_records():

    df = pd.DataFrame({
        "tpep_pickup_datetime": [
            "2025-01-01 10:00:00",
            "2025-01-01 11:00:00"
        ],
        "tpep_dropoff_datetime": [
            "2025-01-01 10:30:00",
            "2025-01-01 10:45:00"
        ],
        "trip_distance": [5.0, -2.0],
        "fare_amount": [20.0, 15.0]
    })

    result = transform_data(df)

    assert len(result) == 1
    assert result.iloc[0]["trip_distance"] == 5.0