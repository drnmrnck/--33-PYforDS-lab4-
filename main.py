import time

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError


DB_USER = "app_user"
DB_PASSWORD = "app_password"
DB_HOST = "127.0.0.1"
DB_PORT = "3306"
DB_NAME = "my_database"

DATABASE_URL = (
    f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


def get_engine_with_retry(max_attempts=10, delay_seconds=10):
    engine = create_engine(DATABASE_URL)

    for attempt in range(1, max_attempts + 1):
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            print("Connected to MySQL successfully.")
            return engine
        except OperationalError as error:
            print(
                f"MySQL is not ready yet. "
                f"Attempt {attempt}/{max_attempts}. "
                f"Retrying in {delay_seconds} seconds..."
            )

            if attempt == max_attempts:
                raise error

            time.sleep(delay_seconds)


def main():
    engine = get_engine_with_retry()

    query = "SELECT * FROM titanic"
    df = pd.read_sql(query, engine)

    print(df)
    print(f"\nDataFrame shape: {df.shape}")


if __name__ == "__main__":
    main()
