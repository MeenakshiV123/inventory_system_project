from database import Database

class Product:
    def __init__(self):
        self.db = Database()

    def add_product(self, name, category, stock, reorder_level, price):
        self.db.execute(
            """
            INSERT INTO products (name, category, stock, reorder_level, price)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (name, category, stock, reorder_level, price)
        )

    def view_products(self):
        cur = self.db.execute("SELECT * FROM products")
        return cur.fetchall()



