import pandas as pd
from app.config import RAW_DATA_PATH, CLEAN_DATA_PATH
from app.data_cleaning import DataCleaner
from app.sentiment import add_sentiment
from app.db import insert_dataframe


def run_pipeline():

    # Step 1: Clean Data
    cleaner = DataCleaner(RAW_DATA_PATH)
    cleaner.process(CLEAN_DATA_PATH)

    # Step 2: Add Sentiment
    df = pd.read_csv(CLEAN_DATA_PATH)
    df = add_sentiment(df)
    df.to_csv(CLEAN_DATA_PATH, index=False)

    # Step 3: Insert into Database
    insert_dataframe(CLEAN_DATA_PATH)

    print("Full ETL pipeline executed successfully!")