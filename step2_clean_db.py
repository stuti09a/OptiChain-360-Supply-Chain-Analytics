import sqlite3
import pandas as pd

df=pd.read_csv("raw_data.csv", encoding="latin1")

selected_cols = [
    'Order Id',
    'order date (DateOrders)',
    'Sales',
    'Order Item Quantity',
    'Order Profit Per Order',
    'Order Region',
    'Product Card Id',
    'Product Name',
    'Category Name',
    'Product Price',
    'Order Status',
    'Days for shipping (real)',
    'Days for shipment (scheduled)',
    'Delivery Status',
    'Shipping Mode',
]

clean_df = df[selected_cols].copy()

clean_df.columns = (
    clean_df.columns.str.lower()
    .str.replace(' ', '_')
    .str.replace('(', '')
    .str.replace(')', '')
)
print(clean_df.columns) 

clean_df.drop_duplicates(inplace=True)

clean_df['order_date_dateorders'] = pd.to_datetime(
    clean_df['order_date_dateorders']
)

# 5. 'optichain.db' नाम का डेटाबेस बनाएं और डेटा डालें
conn = sqlite3.connect('optichain.db')
clean_df.to_sql('supply_chain', conn, if_exists='replace', index=False)
conn.close()

print('Database created and data inserted successfully into optichain.db')
