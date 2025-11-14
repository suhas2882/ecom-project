# generate_data.py
import json
import random
import string
from datetime import datetime, timedelta

random.seed(42)

def random_name():
    return ''.join(random.choices(string.ascii_lowercase, k=6)).capitalize()

def make_email(name):
    return f"{name.lower()}@example.com"

def random_date_within_last_year():
    now = datetime.now()
    delta_days = random.randint(0, 365)
    return (now - timedelta(days=delta_days)).strftime("%Y-%m-%d")

def generate_users(n=25):
    users = []
    for i in range(1, n+1):
        name = random_name()
        users.append({
            "user_id": i,
            "name": name,
            "email": make_email(name)
        })
    return users

CATEGORIES = ["Electronics", "Clothing", "Home", "Books", "Toys"]
def generate_products(n=15):
    products = []
    for i in range(1, n+1):
        pname = ''.join(random.choices(string.ascii_uppercase, k=5))
        products.append({
            "product_id": i,
            "product_name": f"{pname}",
            "category": random.choice(CATEGORIES),
            "price": random.randint(100, 2000)
        })
    return products

def generate_orders_and_items(users, products, order_count=60):
    orders = []
    order_items = []
    oid = 1
    item_id = 1
    for o in range(order_count):
        user = random.choice(users)["user_id"]
        order_date = random_date_within_last_year()
        orders.append({
            "order_id": oid,
            "user_id": user,
            "order_date": order_date
        })
        items_in_order = random.randint(1, 4)
        picked = random.sample(products, k=items_in_order)
        for p in picked:
            qty = random.randint(1, 5)
            order_items.append({
                "order_item_id": item_id,
                "order_id": oid,
                "product_id": p["product_id"],
                "quantity": qty
            })
            item_id += 1
        oid += 1
    return orders, order_items

def generate_reviews(users, products, review_count=40):
    reviews = []
    rid = 1
    for _ in range(review_count):
        prod = random.choice(products)["product_id"]
        user = random.choice(users)["user_id"]
        rating = random.randint(1, 5)
        reviews.append({
            "review_id": rid,
            "product_id": prod,
            "user_id": user,
            "rating": rating,
            "text": "Good product" if rating >= 4 else "Average" if rating == 3 else "Not satisfied",
            "review_date": random_date_within_last_year()
        })
        rid += 1
    return reviews

def write_json(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    users = generate_users(25)
    products = generate_products(15)
    orders, order_items = generate_orders_and_items(users, products, 60)
    reviews = generate_reviews(users, products, 40)

    write_json("users.json", users)
    write_json("products.json", products)
    write_json("orders.json", orders)
    write_json("order_items.json", order_items)
    write_json("reviews.json", reviews)

    print("Created JSON files.")