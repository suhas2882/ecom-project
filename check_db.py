import sqlite3

conn = sqlite3.connect("ecom.db")

tables = [r[0] for r in conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)]
print("Tables:", tables)

for t in ['users', 'products', 'orders', 'order_items', 'reviews']:
    try:
        cnt = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        print(f"{t}: {cnt}")
    except Exception as e:
        print(f"{t}: ERROR ({e})")

conn.close()
