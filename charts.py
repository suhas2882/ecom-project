import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB = "ecom.db"

def load_query(sql):
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

# =======================
#   TOP USERS BY SPEND
# =======================

sql_users = """
SELECT 
    u.user_id,
    u.name,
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

# ================================
#   TOP PRODUCTS BY REVENUE
# ================================

sql_products = """
SELECT 
    p.product_id,
    p.product_name,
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

# Load both datasets
df_users = load_query(sql_users)
df_products = load_query(sql_products)

print("Users loaded:", len(df_users))
print(df_users)

print("Products loaded:", len(df_products))
print(df_products)

# ================================
#   CHART 1: TOP USERS
# ================================

if not df_users.empty:
    plt.figure(figsize=(10, 5))
    plt.bar(df_users["name"], df_users["total_spent"])
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 Users by Total Spend")
    plt.xlabel("User Name")
    plt.ylabel("Total Spend")
    plt.tight_layout()
    plt.savefig("top_users_chart.png")
    plt.close()
    print("Saved: top_users_chart.png")

# ================================
#   CHART 2: TOP PRODUCTS
# ================================

if not df_products.empty:
    plt.figure(figsize=(10, 5))
    plt.bar(df_products["product_name"], df_products["revenue"])
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Product Name")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("top_products_chart.png")
    plt.close()
    print("Saved: top_products_chart.png")

print("Charts generated successfully.")
