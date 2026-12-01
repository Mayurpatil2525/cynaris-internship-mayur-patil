
import pandas as pd
import mysql.connector
from getpass import getpass

# Step 1: Read CSV file
csv_path = "data/Sample - Superstore.csv"

df = pd.read_csv(
    csv_path,
    encoding="latin1",
    dtype={"Postal Code": "string"}
)

print("CSV loaded successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# Step 2: MySQL connection details
username = input("MySQL username [root]: ").strip() or "root"
password = getpass("Enter MySQL root password: ")

conn = None
cursor = None

try:
    conn = mysql.connector.connect(
        host="localhost",
        user=username,
        password=password,
        database="sales_intelligence"
    )

    cursor = conn.cursor()
    print("MySQL connected successfully!")

    # Step 3: Prepare SQL query
    sql = """
    INSERT INTO superstore_sales (
        row_id, order_id, order_date, ship_date,
        ship_mode, customer_id, customer_name, segment,
        country, city, state, postal_code, region,
        product_id, category, sub_category, product_name,
        sales, quantity, discount, profit
    )
    VALUES (
        %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s
    )
    """

    # Step 4: Convert CSV data
    df = df.astype(object).where(pd.notna(df), None)

    rows = [
        tuple(
            None if pd.isna(value)
            else value.item() if hasattr(value, "item")
            else value
            for value in row
        )
        for row in df.itertuples(index=False, name=None)
    ]

    # Step 5: Insert records in batches
    for start in range(0, len(rows), 1000):
        cursor.executemany(sql, rows[start:start + 1000])

    conn.commit()

    # Step 6: Verify imported records
    cursor.execute("SELECT COUNT(*) FROM superstore_sales")
    count = cursor.fetchone()[0]

    print("Data imported successfully!")
    print("Total records in MySQL:", count)

except Exception as e:
    if conn and conn.is_connected():
        conn.rollback()
    print("Import failed:", e)

finally:
    if cursor:
        cursor.close()
    if conn and conn.is_connected():
        conn.close()
