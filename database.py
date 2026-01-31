import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Meenakshi__24",
        database="inventory_db"
    )

