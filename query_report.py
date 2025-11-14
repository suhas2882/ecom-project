# query_report.py
import sqlite3
from prettytable import PrettyTable

DB = "ecom.db"

def run(sql):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    conn.close()
    return cols, rows

def show(title, cols, rows):
    print("\n" + title)
    t = PrettyTable()
    t.field_names = cols
    for r in rows:
        t.add_row(r)
    print(t)

if __name__ == "__main__":
    q1 = """
    SELECT u.user_id, u.name,
           COUNT(DISTINCT o.order_id) AS total_orders,
           SUM(oi.quantity) AS total_items,
           SUM(oi.quantity * p.price) AS total_spent
    FROM users u
    LEFT JOIN orders o ON u.user_id = o.user_id
    LEFT JOIN order_items oi ON o.order_id = oi.order_id
    LEFT JOIN products p ON oi.product_id = p.product_id
    GROUP BY u.user_id
    ORDER BY total_spent DESC
    LIMIT 10;
    """

    q2 = """
    SELECT p.product_id, p.product_name,
           SUM(oi.quantity) AS qty_sold,
           SUM(oi.quantity * p.price) AS revenue,
           AVG(r.rating) AS avg_rating
    FROM products p
    LEFT JOIN order_items oi ON p.product_id = oi.product_id
    LEFT JOIN reviews r ON p.product_id = r.product_id
    GROUP BY p.product_id
    ORDER BY revenue DESC
    LIMIT 10;
    """

    c1, r1 = run(q1)
    show("Top 10 Users by Spend", c1, r1)

    c2, r2 = run(q2)
    show("Top 10 Products by Revenue", c2, r2)
