from database import get_connection

def add_product(name, category, stock, reorder_level, price):
    conn = get_connection()
    cur = conn.cursor()

    query = """
        INSERT INTO products (name, category, stock, reorder_level, price)
        VALUES (%s, %s, %s, %s, %s)
    """
    cur.execute(query, (name, category, stock, reorder_level, price))

    conn.commit()
    conn.close()
    print("✅ Product added successfully")

def view_products():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM products")
    for row in cur.fetchall():
        print(row)

    conn.close()

