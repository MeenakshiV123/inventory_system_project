from database import get_connection

def predict_demand(product_id):
    conn = get_connection()
    cur = conn.cursor()

    query = """
        SELECT quantity
        FROM sales
        WHERE product_id = %s
        ORDER BY sale_date DESC
        LIMIT 5
    """
    cur.execute(query, (product_id,))
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("⚠️ No sales data available")
        return

    quantities = [row[0] for row in rows]
    avg_demand = sum(quantities) / len(quantities)

    print(f"📈 Predicted demand (next period): {avg_demand:.2f}")


def low_stock_alert():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT name, stock, reorder_level
        FROM products
        WHERE stock <= reorder_level
    """)

    rows = cur.fetchall()
    conn.close()

    if rows:
        print("\n⚠️ LOW STOCK ALERT")
        for name, stock, reorder in rows:
            print(f"{name} | Stock: {stock} | Reorder Level: {reorder}")
    else:
        print("✅ All products sufficiently stocked")


def monthly_sales_report():
    conn = get_connection()
    cur = conn.cursor()

    query = """
        SELECT 
            p.name,
            MONTH(s.sale_date) AS month,
            SUM(s.quantity) AS total_sold
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY p.name, MONTH(s.sale_date)
        ORDER BY month
    """

    cur.execute(query)
    rows = cur.fetchall()
    conn.close()

    print("\n📊 Monthly Sales Report")
    for name, month, total in rows:
        print(f"Product: {name} | Month: {month} | Sold: {total}")


def reorder_suggestion():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT p.product_id, p.name, p.stock, p.reorder_level
        FROM products p
    """)
    products = cur.fetchall()

    print("\n⚠️ Reorder Suggestions")

    found = False

    for product_id, name, stock, reorder_level in products:
        # get last 5 sales for demand prediction
        cur.execute("""
            SELECT quantity
            FROM sales
            WHERE product_id = %s
            ORDER BY sale_date DESC
            LIMIT 5
        """, (product_id,))
        sales = cur.fetchall()

        if sales:
            avg_demand = sum(s[0] for s in sales) / len(sales)
            predicted_demand = avg_demand * 1.2  # safety buffer
        else:
            predicted_demand = reorder_level

        suggested_qty = int(max(reorder_level, predicted_demand) - stock)

        if suggested_qty > 0:
            found = True
            print(f"{name} → Order {suggested_qty} units")

    if not found:
        print("All products are sufficiently stocked")

    conn.close()
