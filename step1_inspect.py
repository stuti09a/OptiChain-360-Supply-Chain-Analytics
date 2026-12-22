import os
import pandas as pd

files=[f for f in os.listdir('.') if f.endswith('.csv')]
print("files found:",files)

main_file="raw_data.csv"
if main_file in files:
    df=pd.read_csv(main_file, encoding="latin1")
    print("Data loaded successfully")
    print("rows:",df.shape[0],"columns:",df.shape[1])
    print("columns names:")

    for i,col in enumerate(df.columns):
        print(f"{i}:{col}")
else:
    print(f"{main_file} not found in the current directory.")