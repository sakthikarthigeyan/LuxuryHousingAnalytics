from sqlalchemy import create_engine
from app.config import DB_CONFIG
import pandas as pd


def get_engine():

    connection_string = (
        f"mysql+pymysql://{DB_CONFIG['username']}:"
        f"{DB_CONFIG['password']}@"
        f"{DB_CONFIG['host']}:{DB_CONFIG['port']}/"
        f"{DB_CONFIG['database']}"
    )

    return create_engine(connection_string)


def insert_dataframe(csv_path: str):

    engine = get_engine()
    df = pd.read_csv(csv_path)

    df.to_sql(
        name="luxury_housing_sales",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Data inserted into SQL successfully.")