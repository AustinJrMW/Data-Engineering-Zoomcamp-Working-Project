#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from sqlalchemy import create_engine
import click

@click.command()
@click.option('--pg-user', default='postgres', help='PostgreSQL user')
@click.option('--pg-pass', default='postgres', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5433, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--target_table', default='taxi_zones', help='Target table name')
@click.option('--data_file', default='taxi_zone_lookup.csv', help='Data file path')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, target_table, data_file):
    engine = create_engine(f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')

    df = pd.read_csv(data_file)
    
    df.to_sql(
        name=target_table,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"Inserted {len(df)} rows into {target_table}")

if __name__ == "__main__":
    run()