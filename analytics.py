from database import Database

# 🔹 Base class (Abstraction)
class BaseReport:
    def generate(self):
        pass


# 🔹 Analytics logic (Encapsulation)

class Analytics:
    def __init__(self):
        self.db = Database()

    def predict_demand(self, product_id):
        cur = self.db.execute(
            """
            SELECT quantity FROM sales
            WHERE product_id = %s
            ORDER BY sale_date DESC
            LIMIT 5
            """,
            (product_id,)
        )

        sales = cur.fetchall()

        if not sales:
            return "⚠️ No sales data available"

        avg = sum(row["quantity"] for row in sales) / len(sales)
        return round(avg * 1.2, 2)   # 20% growth factor


    def low_stock_alert(self):
        cur = self.db.execute(
            """
            SELECT product_id, name, stock, reorder_level
            FROM products
            WHERE stock <= reorder_level
            """
        )
        return cur.fetchall()


# 🔹 Inheritance + Method Overriding
class MonthlySalesReport(BaseReport):
    def generate(self):
        db = Database()
        cur = db.execute(
            """
            SELECT p.name, MONTH(s.sale_date), SUM(s.quantity)
            FROM sales s
            JOIN products p ON s.product_id = p.product_id
            GROUP BY p.name, MONTH(s.sale_date)
            """
        )

        print("\n📊 Monthly Sales Report")
        for name, month, total in cur.fetchall():
            print(f"Product: {name} | Month: {month} | Sold: {total}")


class InventoryReport(BaseReport):
    def generate(self):
        db = Database()
        cur = db.execute(
            """
            SELECT name, stock, reorder_level
            FROM products
            """
        )

        print("\n📋 Inventory Report")
        for name, stock, reorder in cur.fetchall():
            status = "✅" if stock > reorder else "⚠️"
            print(f"{status} Product: {name} | Stock: {stock} | Reorder Level: {reorder}")
