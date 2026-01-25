import sys
import os  # Added for file check

# Ensure pandas is installed and available
try:
    import pandas as pd
except ImportError:
    print("Error: pandas is not installed. Please install it using 'pip install pandas'")
    sys.exit(1)

print('arguments:', sys.argv)

if len(sys.argv) < 2:
    print("Usage: python pipeline.py <month>")
    sys.exit(1)

month = int(sys.argv[1])

db = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})
db['month'] = month
print('Database head:\n', db.head())

try:
    db.to_parquet(f'data_month_{month}.parquet')
    print(f"Parquet file created: data_month_{month}.parquet")
    # Check if file exists
    if os.path.exists(f'data_month_{month}.parquet'):
        print("File confirmed to exist.")
    else:
        print("File not found after creation attempt.")
except Exception as e:
    print(f"Error creating Parquet file: {e}")
    sys.exit(1)

print(f'Processing data for month: {month}')