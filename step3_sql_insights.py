import sqlite3
import pandas as pd

conn = sqlite3.connect('optichain.db')

q1 = """
SELECT 
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(order_profit_per_order), 2) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM supply_chain;
"""
print('--- 1. Overall Sales KPIs ---')
print(pd.read_sql(q1, conn))

q2="""
SELECT
    category_name,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(order_profit_per_order), 2) AS total_profit
    FROM supply_chain
    GROUP BY category_name
    ORDER BY SUM(sales) DESC LIMIT 5
    ;
    """
print('--- 2. Top 5 Categories by Sales ---')
print(pd.read_sql(q2, conn))

q3 = """
SELECT
    order_status,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales_impact
FROM supply_chain
GROUP BY order_status
ORDER BY total_orders DESC
;
"""
print('--- 3. Inventory Status ---')
print(pd.read_sql(q3, conn))

q4 = """
SELECT
    shipping_mode,
    ROUND(AVG(days_for_shipping_real), 2) AS avg_actual_days,
    ROUND(AVG(days_for_shipment_scheduled), 2) AS avg_scheduled_days
FROM supply_chain
GROUP BY shipping_mode
;
"""
print('--- 4. Supply Performance ---')
print(pd.read_sql(q4, conn))

conn.close()