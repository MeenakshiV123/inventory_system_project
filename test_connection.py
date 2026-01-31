import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Meenakshi__24",
    database="inventory_db"
)

if conn.is_connected():
    print("✅ Connected to MySQL successfully")

conn.close()
