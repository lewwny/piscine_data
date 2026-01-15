import os
import pandas as pd
from sqlalchemy import create_engine, MetaData, Table
import sqlalchemy

def table_exists(engine, table_name):
    metadata = MetaData()
    metadata.reflect(bind=engine)
    if table_name in metadata.tables:
        print(f"The table '{table_name}' already exists.")
    return table_name in metadata.tables

def main():
    try:
        dirpath = f'/goinfre/{os.getenv("USER")}/subject/customer/'
        engine = create_engine('postgresql://lengarci:mysecretpassword@localhost:5432/piscineds')
        for filename in os.listdir(dirpath):
            if filename.endswith('.csv'):
                path = os.path.join(dirpath, filename)
                tableName = filename[:-4]
            if not table_exists(engine, tableName):
                print(f"Creating table '{tableName}' from file '{filename}'...")
                data = pd.read_csv(path)
                data_types = {
                    "event_time": sqlalchemy.DateTime(),
                    "event_type": sqlalchemy.types.String(length=255),
                    "product_id": sqlalchemy.types.Integer(),
                    "price": sqlalchemy.types.Float(),
                    "user_id": sqlalchemy.types.BigInteger(),
                    "user_session": sqlalchemy.types.UUID(as_uuid=True)
                }
                data.to_sql(tableName, engine, index=False, dtype=data_types)
                print(f"Table '{tableName}' created successfully.")
        engine.dispose()
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()