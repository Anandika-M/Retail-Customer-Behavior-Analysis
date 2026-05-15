import pandas as pd
import sqlite3
import os

def main():
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')
    db_dir = os.path.join(base_dir, 'db')
    
    # Ensure db directory exists
    os.makedirs(db_dir, exist_ok=True)
    db_path = os.path.join(db_dir, 'retail.db')
    
    # Connect to SQLite
    conn = sqlite3.connect(db_path)
    
    # Mapping of CSV files to target table names
    file_mapping = {
        'olist_orders_dataset.csv': 'orders',
        'olist_customers_dataset.csv': 'customers',
        'olist_order_items_dataset.csv': 'order_items',
        'olist_order_payments_dataset.csv': 'payments',
        'olist_products_dataset.csv': 'products',
        'olist_sellers_dataset.csv': 'sellers',
        'olist_order_reviews_dataset.csv': 'reviews',
        'product_category_name_translation.csv': 'category_translation'
    }
    
    # Iterate and load each file
    for filename, table_name in file_mapping.items():
        file_path = os.path.join(data_dir, filename)
        if os.path.exists(file_path):
            print(f"Loading {filename} into table '{table_name}'...")
            df = pd.read_csv(file_path)
            df.to_sql(table_name, conn, if_exists='replace', index=False)
        else:
            print(f"File not found: {filename}")
            
    # Close connection
    conn.close()
    print("Database built successfully.")

if __name__ == '__main__':
    main()
