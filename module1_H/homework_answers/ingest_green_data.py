#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm
import click

dtype = {
    "VendorID": "Int64",
    "lpep_pickup_datetime": "string",
    "lpep_dropoff_datetime": "string",
    "store_and_fwd_flag": "string",
    "RatecodeID": "Int64",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "ehail_fee": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "payment_type": "Int64",
    "trip_type": "Int64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "lpep_pickup_datetime",
    "lpep_dropoff_datetime"
]


@click.command()
@click.option('--pg-user', default='postgres', help='PostgreSQL user')
@click.option('--pg-pass', default='postgres', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5433, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--target_table', default='green_taxi_data', help='Target table name')
@click.option('--data_file', default='green_tripdata_2025-11.parquet', help='Data file path')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, target_table, data_file):
    engine = create_engine(f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')

    chunksize = 100000
    
    df_iter = pd.read_parquet(data_file, engine='pyarrow')
    
    # Convert dtypes
    for col, typ in dtype.items():
        if col in df_iter.columns:
            df_iter[col] = df_iter[col].astype(typ)
    
    # Parse dates
    for col in parse_dates:
        if col in df_iter.columns:
            df_iter[col] = pd.to_datetime(df_iter[col])
    
    # Since parquet is not iterable in chunks like csv, process in chunks
    for i in tqdm(range(0, len(df_iter), chunksize)):
        df_chunk = df_iter.iloc[i:i+chunksize]
        
        if i == 0:
            # Create table schema (no data)
            df_chunk.head(0).to_sql(
                name=target_table,
                con=engine,
                if_exists="replace"
            )
            print("Table created")

        # Insert chunk
        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists="append"
        )

        print(f"Inserted: {len(df_chunk)} rows")

if __name__ == "__main__":
    run()