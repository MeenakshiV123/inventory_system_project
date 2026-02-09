from product import Product
from analytics import Analytics, MonthlySalesReport
from sales import Sales


product = Product()
sale = Sales()
analytics = Analytics()
report = MonthlySalesReport()

while True:
    print("""
1. Add Product
2. View Products
3. Record Sale
4. Predict Demand
5. Low Stock Alert
6. Monthly Sales Report
7. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        product.add_product(
            input("Name: "),
            input("Category: "),
            int(input("Stock: ")),
            int(input("Reorder Level: ")),
            float(input("Price: "))
        )

    elif choice == "2":
        for p in product.view_products():
            print(p)

    elif choice == "3":
        sale.record_sale(
            int(input("Product ID: ")),
            int(input("Quantity: "))
        )

    elif choice == "4":
        pid = int(input("Product ID: "))
        print("📈 Predicted Demand:", analytics.predict_demand(pid))

    elif choice == "5":
        alerts = analytics.low_stock_alert()

        if not alerts:
            print("✅ All products are sufficiently stocked")
        else:
            print("\n⚠️ LOW STOCK ALERT")
            for item in alerts:
                print(
                f"{item['name']} | "
                f"Stock: {item['stock']} | "
                f"Reorder Level: {item['reorder_level']}"
                )


    elif choice == "6":
        report.generate()

    elif choice == "7":
        break

