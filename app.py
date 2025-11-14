import streamlit as st
import sqlite3
import pandas as pd

DB = "ecom.db"

def load_query(sql):
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

# ------------------- SQL QUERIES ---------------------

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

# ------------------- STREAMLIT UI ---------------------

st.title("📊 E-Commerce Analytics Dashboard")

page = st.sidebar.selectbox(
    "Select Report",
    ["Top Users", "Top Products"]
)

# ------------------- TOP USERS PAGE ---------------------

if page == "Top Users":
    st.header("🏆 Top 10 Users by Total Spend")
    df = load_query(sql_users)
    st.dataframe(df, use_container_width=True)

    st.subheader("💰 Total Spend (Bar Chart)")
    st.bar_chart(df.set_index("name")["total_spent"])

# ---------------- TOP PRODUCTS PAGE ---------------------

if page == "Top Products":
    st.header("📦 Top 10 Products by Revenue")
    df = load_query(sql_products)
    st.dataframe(df, use_container_width=True)

    st.subheader("📈 Revenue (Bar Chart)")
    st.bar_chart(df.set_index("product_name")["revenue"])
