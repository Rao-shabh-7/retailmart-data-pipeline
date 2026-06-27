import sqlite3
import pandas as pd

conn = sqlite3.connect("database/retailmart.db")
df = pd.read_sql_query('SELECT * FROM retail_sales;', conn)

# Export full table
out_full = 'database/retail_sales_full.csv'
df.to_csv(out_full, index=False)

# Revenue by store
by_store = df.groupby(['store_id','store_name'], as_index=False)['total_revenue'].sum()
by_store = by_store.sort_values('total_revenue', ascending=False)
out_store = 'database/revenue_by_store.csv'
by_store.to_csv(out_store, index=False)

# Revenue by product
by_product = df.groupby(['product_id','product_name'], as_index=False)['total_revenue'].sum()
by_product = by_product.sort_values('total_revenue', ascending=False)
out_product = 'database/revenue_by_product.csv'
by_product.to_csv(out_product, index=False)

# Print short summaries
print('Exported full table to:', out_full)
print('Top revenue by store:')
print(by_store.to_string(index=False))
print('\nTop revenue by product:')
print(by_product.to_string(index=False))

conn.close()
