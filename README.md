OptiChain 360: Sales, Inventory & Delivery Analytics


Why I Built This Project

While working with retail data, I noticed that sales, stock levels, and delivery delays are often analyzed separately. When that happens, businesses either run out of their best-selling items or spend too much money storing slow-moving stock.
I built OptiChain 360 to bring all three pieces together—using SQL to organize the data, Python to group products by revenue importance, and Power BI to build a clear, 3-page report for day-to-day business decisions.

Tools Used

• SQL (SQLite): Cleaned 180,000+ raw retail order records, stored them in a relational table, and wrote queries to track total revenue, profit, and shipping delays.
• Python (Pandas, NumPy): Calculated cumulative sales and applied ABC Inventory Classification (the 80/20 rule) to label products into Class A, B, and C.
• Power BI Desktop: Built a 3-page interactive dashboard with custom DAX measures (Profit Margin %) and filters so anyone can explore the numbers easily.

What I Found in the Data

• A Small Group Drives Most Revenue: Out of all unique products, a small set of Class A items brings in nearly 80% of the total sales ($12.30M). Keeping these items in stock is critical.
• Profit Concentration: Overall profit stands at $3.97M across 65.75K orders, with top sports and outdoor categories leading the revenue charts.
• Shipping Bottlenecks: Comparing scheduled vs. actual delivery days showed that certain shipping modes consistently run behind schedule, creating late-delivery risks.

Inside the 3-Page Power BI Dashboard

1. Sales Overview: Shows headline numbers (Total Sales, Total Profit, Total Orders), top-performing categories, and yearly sales trends with a category dropdown filter.
2. ABC Inventory & Order Risk: Breaks down revenue share across Class A, B, and C products and tracks canceled or held orders.
3. Supply & Delivery Performance: Compares scheduled vs. actual shipping days across different shipping modes and shows on-time vs. late delivery percentages.
(You can view the dashboard visuals in the /screenshots folder or download OptiChain_360_Report.pdf and OptiChain_360.pbix directly from this repository.)

Project Files & How to Run

• step1_inspect.py – Checks raw dataset columns, row counts, and data types.
• step2_clean_db.py – Cleans column names, formats order dates, and loads the data into optichain.db.
• step3_sql_insights.py – Runs SQL queries for category sales, order statuses, and shipping times.
• step4_abc_analysis.py – Runs ABC classification using Pandas/NumPy and exports optichain_final.csv.
• OptiChain_360.pbix – The final Power BI dashboard file.
To run this locally, download the DataCo Smart Supply Chain Dataset from Kaggle, place it in the project folder, and run step2 through step4 in order before refreshing the .pbix file.

Future Production Architecture (Scaling to Cloud PostgreSQL & Star Schema)
