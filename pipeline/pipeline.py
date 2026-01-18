import sys


print('arguments', sys.argv)

import pandas as pd

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df.head())
month = sys.argv[1]

df.to_parquet(f"output_{month}.parquet")



month = int(sys.argv[1])
print(month)

print(f'hello pipeline, month ={month}')

