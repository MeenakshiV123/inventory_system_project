from product import add_product, view_products
from sales import record_sale
from analytics import monthly_sales_report, predict_demand, low_stock_alert, reorder_suggestion

while True:
    print("""
1. Add Product
2. View Products
3. Record Sale
4. Predict Demand
5. Low Stock Alert
6. Monthly Sales Report
7. Reorder Suggestion       
""")
    choice = input("Enter choice: ")

    if choice == "1":
        add_product(
            input("Name: "),
            input("Category: "),
            int(input("Stock: ")),
            int(input("Reorder Level: ")),
            float(input("Price: "))
        )
    elif choice == "2":
        view_products()
    elif choice == "3":
        record_sale(
            int(input("Product ID: ")),
            int(input("Quantity: "))
        )
    elif choice == "4":
        predict_demand(int(input("Product ID: ")))
    elif choice == "5":
        low_stock_alert()
    elif choice == "6":
        monthly_sales_report()
    elif choice == "7":
        reorder_suggestion()
        break
    else:
        print("❌ Invalid choice")
