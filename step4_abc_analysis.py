import sqlite3
import pandas as pd
import numpy as np

conn=sqlite3.connect("optichain.db")
df=pd.read_sql("SELECT * FROM supply_chain",conn)
conn.close()

prod_df=df.groupby("product_name")["sales"].sum().reset_index()
prod_df=prod_df.sort_values(by="sales",ascending=False)

prod_df["cum_sales"]=prod_df["sales"].cumsum()
prod_df["cum_perc"]=prod_df["cum_sales"]/prod_df["sales"].sum()

conditions=[
    prod_df["cum_perc"] <=0.8,
    (prod_df["cum_perc"]>=0.8) & (prod_df["cum_perc"]<=0.95),
    prod_df["cum_perc"] >= 0.95
]

choices=["A","B","C"]

prod_df["abc_class"]=np.select(conditions,choices,default="C")

final_df=pd.merge(df,prod_df[["product_name", "abc_class"]], on="product_name", how="left")

print("ABC Classification of Products")
print(final_df["abc_class"].value_counts())

final_df.to_csv("optichain_final.csv", index=False)
print("\nFinal dataset with ABC classification saved to 'optichain_final.csv'")

