# CSV-to-Database ETL Pipeline 🧩

### 📄 Project Overview
A simple yet powerful **ETL (Extract–Transform–Load)** pipeline that automates data ingestion from CSV files into a **PostgreSQL** database.  
This project demonstrates the fundamentals of **Data Engineering** — data extraction, transformation, and database loading — using **Python** and **Pandas**.

---

### 🧱 Tech Stack
- **Programming:** Python (Pandas, SQLAlchemy)
- **Database:** PostgreSQL
- **Tools:** Docker (optional), Airflow (optional)
- **Libraries:** pandas, sqlalchemy, psycopg2

---

### ⚙️ How It Works
1. **Extract:** Reads multiple CSV files from `/data/raw/`.
2. **Transform:** Cleans missing values, converts dates, and computes `total_amount`.
3. **Load:** Inserts processed data into PostgreSQL using SQLAlchemy.

---

### 🗃️ Database Schema
| Column Name   | Type      | Description |
|----------------|-----------|--------------|
| order_id       | SERIAL    | Unique order ID |
| customer_name  | VARCHAR   | Customer's name |
| product        | VARCHAR   | Purchased item |
| quantity       | INT       | Quantity ordered |
| price          | FLOAT     | Price per item |
| order_date     | DATE      | Date of purchase |
| total_amount   | FLOAT     | Calculated (quantity × price) |

---

### 🚀 Run Locally
```bash
# Clone repository
git clone https://github.com/<your-username>/csv-to-db-etl.git
cd csv-to-db-etl

# Install dependencies
pip install -r requirements.txt

# Create PostgreSQL database
psql -U postgres
CREATE DATABASE sales_db;

# Run ETL script
python etl_pipeline.py
