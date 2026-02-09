import mysql.connector

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Meenakshi__24",
            database="inventory_db"
        )

    def execute(self, query, params=None):
        self.cursor = self.conn.cursor(dictionary=True)

        self.cursor.execute(query, params)

        # commit ONLY if data is modified
        if query.strip().lower().startswith(("insert", "update", "delete")):
            self.conn.commit()
            


        return self.cursor



