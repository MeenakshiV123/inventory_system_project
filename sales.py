from database import Database

class Sales:
    def __init__(self):
        self.db = Database()

    def record_sale(self, product_id, quantity):
        cur = self.db.execute(
            "SELECT stock FROM products WHERE product_id = %s",
            (product_id,)
        )

        row = cur.fetchone()
        if not row:
            print("❌ Product not found")
            return

        stock = row["stock"]   # ✅ FIXED LINE

        if stock < quantity:
            print("❌ Not enough stock")
            return

        self.db.execute(
        """
         INSERT INTO sales (product_id, quantity, sale_date)
        VALUES (%s, %s, NOW())
        """,
        (product_id, quantity)
    )


        self.db.execute(
            "UPDATE products SET stock = stock - %s WHERE product_id = %s",
            (quantity, product_id)
        )

        print("✅ Sale recorded successfully")




