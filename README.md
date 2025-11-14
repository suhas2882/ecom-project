# E-commerce Data Engineering Project

This project generates synthetic e-commerce data, loads it into an SQLite database, and produces analytical reports using SQL.

---

## 📁 Project Files

| File Name              | Purpose |
|------------------------|---------|
| `generate_data.py`     | Creates 5 JSON files with synthetic e-commerce data |
| `ingest_to_sqlite.py`  | Loads JSON data into `ecom.db` (SQLite database) |
| `query_report.py`      | Runs SQL queries and prints formatted analytical reports |
| `ecom.db`              | SQLite database generated after ingestion |
| `run_all.bat` (optional) | One-click Windows automation for the whole pipeline |

---

## 📦 JSON Files Created

Running `generate_data.py` produces:

- `users.json`
- `products.json`
- `orders.json`
- `order_items.json`
- `reviews.json`

These act as raw datasets for the pipeline.

---

## 🛠️ How to Run the Project (Windows / Cursor)

### 1️⃣ Create Virtual Environment

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\.venv\Scripts\Activate.ps1
```

### 2️⃣ Install Required Package

```powershell
pip install prettytable
```

### 3️⃣ Generate the Data

```powershell
python generate_data.py
```

### 4️⃣ Ingest into SQLite Database

```powershell
python ingest_to_sqlite.py
```

This will create a file named **`ecom.db`**.

### 5️⃣ Run Analytics Report

```powershell
python query_report.py
```

This will display:

- Top 10 Users by Spending  
- Top 10 Products by Revenue & Ratings  

---

## 🧪 Example Output

```
Top 10 Users by Spend
+---------+--------+--------------+-------------+-------------+
| user_id | name   | total_orders | total_items | total_spent |
+---------+--------+--------------+-------------+-------------+
|   ...   |  ...   |      ...     |     ...     |     ...     |
```

---

## 🚀 Optional: One-Click Run (Windows)

Create a file named `run_all.bat`:

```
@echo off
python -m venv .venv
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    ". .venv\\Scripts\\Activate.ps1; ^
     pip install prettytable; ^
     python generate_data.py; ^
     python ingest_to_sqlite.py; ^
     python query_report.py; ^
     pause"
```

Double-click to run the whole project automatically.

---

## 💡 Next Improvements (I can generate these for you)

- Add charts with matplotlib (bar graphs showing spend & revenue)
- Export SQL reports to CSV
- Build a Streamlit dashboard for interactive viewing
- Add more SQL queries (revenue by month, top categories, etc.)
- Push the project to GitHub with a proper folder structure

---

If you want, I can generate:

✅ Charts  
✅ Streamlit dashboard  
✅ Exports  
✅ GitHub setup  

Just tell me **which one you want next**.  
