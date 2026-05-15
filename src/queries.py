import sqlite3
import pandas as pd
import os

def get_connection():
    # grab the db file path relative to this script
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, 'db', 'retail.db')
    return sqlite3.connect(db_path)

def get_monthly_revenue_trend():
    # get the total payment value for delivered orders grouped by year-month
    query = """
        SELECT 
            strftime('%Y-%m', o.order_purchase_timestamp) AS month, 
            SUM(p.payment_value) AS total_revenue
        FROM orders o
        JOIN payments p ON o.order_id = p.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY month
        ORDER BY month ASC
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    # clean out any null months that might exist
    return df.dropna()

def get_top_categories_revenue():
    # calculate total revenue and order count per category for delivered orders
    query = """
        SELECT 
            c.product_category_name_english AS category,
            SUM(p.payment_value) AS total_revenue,
            COUNT(DISTINCT o.order_id) AS order_count
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        JOIN products pr ON oi.product_id = pr.product_id
        JOIN category_translation c ON pr.product_category_name = c.product_category_name
        JOIN payments p ON o.order_id = p.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY category
        ORDER BY total_revenue DESC
        LIMIT 10
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_customer_state_distribution():
    # find out where our customers are coming from and how many orders they make
    query = """
        SELECT 
            c.customer_state AS state,
            COUNT(DISTINCT c.customer_unique_id) AS customer_count,
            COUNT(DISTINCT o.order_id) AS order_count
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY state
        ORDER BY customer_count DESC
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_average_delivery_time():
    # compute the difference in days between purchase and actual customer delivery
    query = """
        SELECT 
            AVG(julianday(order_delivered_customer_date) - julianday(order_purchase_timestamp)) AS avg_delivery_days,
            MIN(julianday(order_delivered_customer_date) - julianday(order_purchase_timestamp)) AS min_delivery_days,
            MAX(julianday(order_delivered_customer_date) - julianday(order_purchase_timestamp)) AS max_delivery_days
        FROM orders
        WHERE order_status = 'delivered'
          AND order_delivered_customer_date IS NOT NULL
          AND order_purchase_timestamp IS NOT NULL
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_payment_type_distribution():
    # break down the types of payments used across all orders
    query = """
        SELECT 
            payment_type,
            COUNT(*) AS count,
            SUM(payment_value) AS total_value
        FROM payments
        GROUP BY payment_type
        ORDER BY count DESC
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # calculate the percentage for each payment type
    total_count = df['count'].sum()
    df['percentage'] = (df['count'] / total_count) * 100
    return df

def get_review_score_distribution():
    # group reviews by the 1 to 5 score
    query = """
        SELECT 
            review_score AS score,
            COUNT(*) AS count
        FROM reviews
        GROUP BY score
        ORDER BY score DESC
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # figure out the percentage for each score
    total_count = df['count'].sum()
    df['percentage'] = (df['count'] / total_count) * 100
    return df

def get_late_delivery_rate():
    # figure out what percentage of delivered orders arrived after the estimated date each month
    query = """
        SELECT 
            strftime('%Y-%m', order_purchase_timestamp) AS month,
            COUNT(order_id) AS total_orders,
            SUM(CASE WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 1 ELSE 0 END) AS late_orders
        FROM orders
        WHERE order_status = 'delivered'
          AND order_delivered_customer_date IS NOT NULL
          AND order_estimated_delivery_date IS NOT NULL
        GROUP BY month
        ORDER BY month ASC
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # calculate the rate and drop any null months
    df['late_rate'] = (df['late_orders'] / df['total_orders']) * 100
    return df.dropna()

def get_repeat_customer_rate():
    # find out how many distinct people made more than one order
    query = """
        WITH customer_orders AS (
            SELECT 
                c.customer_unique_id,
                COUNT(DISTINCT o.order_id) AS num_orders
            FROM customers c
            JOIN orders o ON c.customer_id = o.customer_id
            WHERE o.order_status = 'delivered'
            GROUP BY c.customer_unique_id
        )
        SELECT 
            COUNT(*) AS total_customers,
            SUM(CASE WHEN num_orders > 1 THEN 1 ELSE 0 END) AS repeat_customers
        FROM customer_orders
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # calculate repeat rate percentage
    df['repeat_rate_percentage'] = (df['repeat_customers'] / df['total_customers']) * 100
    return df

def get_top_sellers_revenue():
    # grab the top 10 sellers by total revenue for delivered orders
    query = """
        SELECT 
            s.seller_id,
            s.seller_city,
            s.seller_state,
            SUM(oi.price) AS total_revenue,
            COUNT(DISTINCT o.order_id) AS order_count
        FROM order_items oi
        JOIN sellers s ON oi.seller_id = s.seller_id
        JOIN orders o ON oi.order_id = o.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY s.seller_id, s.seller_city, s.seller_state
        ORDER BY total_revenue DESC
        LIMIT 10
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_average_order_value_over_time():
    # track how the average order value changes month by month
    query = """
        WITH monthly_orders AS (
            SELECT 
                strftime('%Y-%m', o.order_purchase_timestamp) AS month,
                o.order_id,
                SUM(p.payment_value) AS order_total
            FROM orders o
            JOIN payments p ON o.order_id = p.order_id
            WHERE o.order_status = 'delivered'
            GROUP BY month, o.order_id
        )
        SELECT 
            month,
            AVG(order_total) AS avg_order_value
        FROM monthly_orders
        GROUP BY month
        ORDER BY month ASC
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df.dropna()

def get_total_revenue():
    # simple metric for the total revenue across all delivered orders
    query = """
        SELECT SUM(p.payment_value) AS total_revenue
        FROM orders o
        JOIN payments p ON o.order_id = p.order_id
        WHERE o.order_status = 'delivered'
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df['total_revenue'].iloc[0]

def get_total_orders():
    # total count of delivered orders
    query = """
        SELECT COUNT(order_id) AS total_orders
        FROM orders
        WHERE order_status = 'delivered'
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df['total_orders'].iloc[0]

def get_total_customers():
    # count distinct customers who have made a delivered order
    query = """
        SELECT COUNT(DISTINCT c.customer_unique_id) AS total_customers
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        WHERE o.order_status = 'delivered'
    """
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df['total_customers'].iloc[0]

