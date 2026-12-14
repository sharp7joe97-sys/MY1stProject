from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data


def run_pipeline():

    print("STARTING DATA PIPELINE")

    raw_data = extract_data()

    cleaned_data = transform_data(raw_data)

    load_data(cleaned_data)

    print("PIPELINE COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    run_pipeline()