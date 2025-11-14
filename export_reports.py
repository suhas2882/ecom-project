# export_reports.py
import sqlite3
import csv

DB = "ecom.db"

def run_query(sql):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    conn.close()
    return cols, rows

def export_to_csv(filename, columns, rows):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)
    print(f"Saved: {filename}")

if __name__ == "__main__":
    # Query 1: Top Users
    sql_users = """
    SELECT u.user_id, u.name,
           COUNT(DISTINCT o.order_id) AS total_orders,
           SUM(oi.quantity) AS total_items,
           SUM(oi.quantity * p.price) AS total_spent
    FROM users u
    LEFT JOIN orders o ON u.user_id = o.user_id
    LEFT JOIN order_items oi ON o.order_id = oi.order_id
    LEFT JOIN products p ON oi.product_id = p.product_id
    GROUP BY u.user_id
    ORDER BY total_spent DESC;
    """

    columns, rows = run_query(sql_users)
    export_to_csv("top_users.csv", columns, rows)

    # Query 2: Top Products
    sql_products = """
    SELECT p.product_id, p.product_name,
           SUM(oi.quantity) AS qty_sold,
           SUM(oi.quantity * p.price) AS revenue,
           AVG(r.rating) AS avg_rating
    FROM products p
    LEFT JOIN order_items oi ON p.product_id = oi.product_id
    LEFT JOIN reviews r ON p.product_id = r.product_id
    GROUP BY p.product_id
    ORDER BY revenue DESC;
    """

    columns, rows = run_query(sql_products)
    export_to_csv("top_products.csv", columns, rows)

    print("\nExport completed!")
