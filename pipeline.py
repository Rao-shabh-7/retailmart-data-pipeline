import pandas as pd
import numpy as np
import sqlite3

def run_pipeline():
    sales=pd.read_csv("data/sales_data.csv")
    products=pd.read_csv("data/products.csv")
    stores=pd.read_csv("data/stores.csv")
    sales=sales.drop_duplicates()
    sales["quantity"]=sales["quantity"].fillna(0)
    sales=sales.dropna(subset=["amount"])
    sales["sale_date"]=pd.to_datetime(sales["sale_date"])
    sales["amount"]=sales["amount"].astype(float)
    merged=sales.merge(products,on="product_id").merge(stores,on="store_id")
    merged["total_revenue"]=merged["quantity"]*merged["price"]
    conn=sqlite3.connect("database/retailmart.db")
    merged.to_sql("retail_sales",conn,if_exists="replace",index=False)
    print(merged.head())
    conn.close()

if __name__=="__main__":
    run_pipeline()
