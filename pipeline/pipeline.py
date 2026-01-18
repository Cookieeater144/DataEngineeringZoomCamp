import sys


print('arguments', sys.argv)

import pandas as pd

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df.head())



month = int(sys.argv[1])
print(month)

print(f'hello pipeline, month ={month}')

