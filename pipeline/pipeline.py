import sys

import pandas as pd

print('arguments:', sys.argv)

month = int(sys.argv[1])

db = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})
print('Database head:\n', db.head())

db.to_parquet(f'/tmp/data_month_{month}.parquet')

print(f'Processing data for month: {month}')