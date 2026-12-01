import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL root password: ")

try:
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="sales_intelligence"
    )

    print("MySQL Connection Successful!")

    conn.close()

except mysql.connector.Error as err:
    print("Connection Error:", err)