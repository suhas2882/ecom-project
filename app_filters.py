import streamlit as st
import sqlite3
import pandas as pd

DB = "ecom.db"

def load_query(sql, params=None):
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(sql, conn, params=params)
    conn.close()
    return df

# Load categories
try:
    cat_df = load_query("SELECT DISTINCT category FROM products;")
    categories = ["All"] + sorted(cat_df['category'].dropna().tolist())
except Exception:
    categories = ["All"]

st.title("📊 E-Commerce Dashboard (Filters)")

st.sidebar.header("Filters")
sel_cat = st.sidebar.selectbox("Category", categories)
min_rating = st.sidebar.slider("Min avg rating", 0.0, 5.0, 0.0, 0.5)

sql_users = """
SELECT u.user_id, u.name,
       COUNT(DISTINCT o.order_id) AS total_orders,
       COALESCE(SUM(oi.quantity),0) AS total_items,
       COALESCE(SUM(oi.quantity * p.price),0) AS total_spent
FROM users u
LEFT JOIN orders o ON u.user_id = o.user_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN products p ON oi.product_id = p.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
WHERE (1=1)
"""

params = {}
if sel_cat != "All":
    sql_users += " AND p.category = :cat "
    params['cat'] = sel_cat

sql_users += """
GROUP BY u.user_id
ORDER BY total_spent DESC
LIMIT 100;
"""

df_users = load_query(sql_users, params)
st.header("🏆 Top Users (filtered)")
st.dataframe(df_users, use_container_width=True)
if not df_users.empty:
    st.bar_chart(df_users.set_index("name")["total_spent"])

sql_products = """
SELECT p.product_id, p.product_name, p.category,
       COALESCE(SUM(oi.quantity),0) AS qty_sold,
       COALESCE(SUM(oi.quantity * p.price),0) AS revenue,
       ROUND(AVG(r.rating),2) AS avg_rating
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
WHERE (1=1)
"""

params2 = {'min_rating': min_rating}
if sel_cat != "All":
    sql_products += " AND p.category = :cat "
    params2['cat'] = sel_cat

sql_products += """
GROUP BY p.product_id
HAVING COALESCE(avg_rating,0) >= :min_rating
ORDER BY revenue DESC
LIMIT 100;
"""

df_products = load_query(sql_products, params2)
st.header("📦 Top Products (filtered)")
st.dataframe(df_products, use_container_width=True)
if not df_products.empty:
    st.bar_chart(df_products.set_index("product_name")["revenue"])
