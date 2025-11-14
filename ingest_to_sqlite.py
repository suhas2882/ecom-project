# ingest_to_sqlite.py (patched to use INSERT OR IGNORE)
import json, sqlite3, os
DB = "ecom.db"
def load_json(name):
    with open(name, encoding="utf-8") as f:
        return json.load(f)
def create_tables(cur):
    cur.execute("CREATE TABLE IF NOT EXISTS users(user_id INTEGER PRIMARY KEY, name TEXT, email TEXT);")
    cur.execute("CREATE TABLE IF NOT EXISTS products(product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT, price INTEGER);")
    cur.execute("CREATE TABLE IF NOT EXISTS orders(order_id INTEGER PRIMARY KEY, user_id INTEGER, order_date TEXT);")
    cur.execute("CREATE TABLE IF NOT EXISTS order_items(order_item_id INTEGER PRIMARY KEY, order_id INTEGER, product_id INTEGER, quantity INTEGER);")
    cur.execute("CREATE TABLE IF NOT EXISTS reviews(review_id INTEGER PRIMARY KEY, product_id INTEGER, user_id INTEGER, rating INTEGER, text TEXT, review_date TEXT);")
def insert(cur, table, rows, cols):
    if not rows: return 0
    placeholders = ",".join("?" for _ in cols)
    colnames = ",".join(cols)
    sql = f"INSERT OR IGNORE INTO {table} ({colnames}) VALUES ({placeholders})"
    data = [[r.get(c) for c in cols] for r in rows]
    cur.executemany(sql, data)
    return len(data)
if __name__ == "__main__":
    if not os.path.exists("users.json"): raise SystemExit("Run generate_data.py first.")
    users = load_json("users.json"); products = load_json("products.json")
    orders = load_json("orders.json"); order_items = load_json("order_items.json"); reviews = load_json("reviews.json")
    conn = sqlite3.connect(DB); cur = conn.cursor()
    create_tables(cur); cur.execute("PRAGMA foreign_keys = ON;")
    inserted={}
    inserted['users']=insert(cur,"users",users,["user_id","name","email"])
    inserted['products']=insert(cur,"products",products,["product_id","product_name","category","price"])
    inserted['orders']=insert(cur,"orders",orders,["order_id","user_id","order_date"])
    inserted['order_items']=insert(cur,"order_items",order_items,["order_item_id","order_id","product_id","quantity"])
    inserted['reviews']=insert(cur,"reviews",reviews,["review_id","product_id","user_id","rating","text","review_date"])
    conn.commit(); conn.close(); print("Inserted (attempted) rows:", inserted)
