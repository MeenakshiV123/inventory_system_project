from database import get_connection
from datetime import date

def record_sale(product_id, quantity):
    conn = get_connection()
    cur = conn.cursor()

    try:
        # 1. Get current stock
        cur.execute(
            "SELECT stock FROM products WHERE product_id = %s",
            (product_id,)
        )
        result = cur.fetchone()

        if not result:
            print("❌ Product not found")
            return

        stock = result[0]

        if quantity > stock:
            print("❌ Insufficient stock")
            return

        # 2. Insert sale record
        cur.execute("""
            INSERT INTO sales (product_id, quantity, sale_date)
            VALUES (%s, %s, %s)
        """, (product_id, quantity, date.today()))

        # 3. Update product stock
        cur.execute("""
            UPDATE products
            SET stock = stock - %s
            WHERE product_id = %s
        """, (quantity, product_id))

        conn.commit()
        print("✅ Sale recorded successfully")

    except Exception as e:
        conn.rollback()
        print("❌ Error:", e)

    finally:
        conn.close()
