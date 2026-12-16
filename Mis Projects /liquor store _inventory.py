
# ============================================================
# LIQUOR STORE INVENTORY AND SALES ANALYTICS SYSTEM
# ============================================================

# -------------------- PRODUCT DATA --------------------

products = [
    {"id": 1, "name": "Jack Daniels", "category": "Liquor",
     "cost": 22.00, "price": 32.99, "stock": 15, "sold": 10},

    {"id": 2, "name": "Tito Vodka", "category": "Liquor",
     "cost": 18.00, "price": 27.99, "stock": -5, "sold": 15},

    {"id": 3, "name": "Bud Light 30 Pack", "category": "Beer",
     "cost": 22.00, "price": 29.99, "stock": 20, "sold": 25},

    {"id": 4, "name": "Corona 12 Pack", "category": "Beer",
     "cost": 15.00, "price": 21.99, "stock": -3, "sold": 18},

    {"id": 5, "name": "Josh Cabernet", "category": "Wine",
     "cost": 10.00, "price": 16.99, "stock": 12, "sold": 12},

    {"id": 6, "name": "Yellow Tail Chardonnay", "category": "Wine",
     "cost": 7.00, "price": 12.99, "stock": 8, "sold": 8},

    {"id": 7, "name": "Coca Cola 12 Pack", "category": "Soda",
     "cost": 5.00, "price": 8.99, "stock": 30, "sold": 30},

    {"id": 8, "name": "Red Bull 4 Pack", "category": "Soda",
     "cost": 6.00, "price": 10.99, "stock": -2, "sold": 20},

    {"id": 9, "name": "High Noon 8 Pack", "category": "RTDs",
     "cost": 16.00, "price": 22.99, "stock": 14, "sold": 22},

    {"id": 10, "name": "Twisted Tea 12 Pack", "category": "RTDs",
     "cost": 14.00, "price": 20.99, "stock": 10, "sold": 16},

    {"id": 11, "name": "Franzia Box Wine", "category": "Box Wine",
     "cost": 12.00, "price": 18.99, "stock": 6, "sold": 9}
]


# -------------------- 1. VIEW INVENTORY --------------------

def view_inventory():

    print("\n========== CURRENT INVENTORY ==========")

    print(f"{'ID':<5}{'Product':<28}{'Category':<12}{'Stock':<10}")

    print("---" * 60)

    for product in products:
        print(
            f"{product['id']:<5}"
            f"{product['name']:<28}"
            f"{product['category']:<12}"
            f"{product['stock']:<10}"
        )


# -------------------- 2. NEGATIVE INVENTORY --------------------

def show_negative_inventory():

    print("\n========== NEGATIVE INVENTORY ==========")

    found = False

    for product in products:

        if product["stock"] < 0:

            print(
                f"ID: {product['id']} | "
                f"Product: {product['name']} | "
                f"Stock: {product['stock']}"
            )

            found = True

    if not found:
        print("No negative inventory found.")


# -------------------- 3. ADD / FIX INVENTORY --------------------

def add_inventory():

    print("\n========== FIX NEGATIVE INVENTORY ==========")

    show_negative_inventory()

    try:
        product_id = int(input("\nEnter product ID to update: "))
        quantity = int(input("Enter quantity to add: "))

        if quantity <= 0:
            print("Please enter a quantity greater than zero.")
            return

        for product in products:

            if product["id"] == product_id:

                product["stock"] += quantity

                print("\nInventory updated successfully!")
                print("Product:", product["name"])
                print("New stock:", product["stock"])

                return

        print("Invalid product ID.")

    except ValueError:
        print("Please enter a valid number.")


# -------------------- 4. SALES BY CATEGORY --------------------

def category_sales():

    print("\n========== SALES BY CATEGORY ==========")

    sales_by_category = {}

    for product in products:

        category = product["category"]

        sales = product["sold"] * product["price"]

        if category in sales_by_category:
            sales_by_category[category] += sales

        else:
            sales_by_category[category] = sales

    for category, sales in sales_by_category.items():

        print(f"{category:<15} ${sales:,.2f}")

    highest_category = max(
        sales_by_category,
        key=sales_by_category.get
    )

    print("\nHighest Selling Category:", highest_category)

    print(
        "Total Sales:",
        f"${sum(sales_by_category.values()):,.2f}"
    )


# -------------------- 5. CATEGORY SALES PERCENTAGE --------------------

def sales_percentage():

    print("\n========== CATEGORY SALES PERCENTAGE ==========")

    sales_by_category = {}

    for product in products:

        category = product["category"]

        sales = product["sold"] * product["price"]

        if category in sales_by_category:
            sales_by_category[category] += sales

        else:
            sales_by_category[category] = sales

    total_sales = sum(sales_by_category.values())

    if total_sales == 0:
        print("No sales recorded.")
        return

    for category, sales in sales_by_category.items():

        percentage = (sales / total_sales) * 100

        print(
            f"{category:<15} "
            f"${sales:,.2f} "
            f"({percentage:.2f}%)"
        )


# -------------------- 6. FINANCIAL REPORT --------------------

def financial_report():

    print("\n========== FINANCIAL REPORT ==========")

    total_sales = 0
    total_cogs = 0
    inventory_cost = 0

    for product in products:

        # Total revenue from products sold
        sales = product["sold"] * product["price"]

        total_sales += sales

        # Cost of goods sold
        cogs = product["sold"] * product["cost"]

        total_cogs += cogs

        # Current inventory value
        # Negative stock is counted as zero for this calculation
        current_stock = max(product["stock"], 0)

        inventory_cost += current_stock * product["cost"]

    gross_profit = total_sales - total_cogs

    if total_sales > 0:
        profit_margin = (gross_profit / total_sales) * 100
    else:
        profit_margin = 0

    print(f"Total Sales Revenue:       ${total_sales:,.2f}")
    print(f"Cost of Goods Sold:        ${total_cogs:,.2f}")
    print(f"Current Inventory Cost:    ${inventory_cost:,.2f}")
    print("-" * 45)
    print(f"Gross Profit:              ${gross_profit:,.2f}")
    print(f"Gross Profit Margin:       {profit_margin:.2f}%")

    if inventory_cost > 0:

        sales_inventory_ratio = (
            total_sales / inventory_cost
        ) * 100

        print(
            f"Sales vs Inventory Cost:   "
            f"{sales_inventory_ratio:.2f}%"
        )

    else:
        print("Sales vs Inventory Cost: Not available")

    print("\nNote:")
    print("Gross profit = Sales Revenue - Cost of Goods Sold.")
    print("Inventory cost = Cost of products currently in stock.")
    print("Sales vs Inventory Cost is a comparison ratio,")
    print("not the same as profit margin.")


# -------------------- 7. MAIN MENU --------------------

def main():

    while True:

        print("\n")
        print("=" * 50)
        print("       LIQUOR STORE ANALYTICS SYSTEM")
        print("=" * 50)

        print("1. View Inventory")
        print("2. Show Negative Inventory")
        print("3. Add / Fix Inventory")
        print("4. Sales by Category")
        print("5. Category Sales Percentage")
        print("6. Financial Report")
        print("7. Exit")

        print("=" * 50)

        choice = input("Select an option (1-7): ")

        if choice == "1":
            view_inventory()

        elif choice == "2":
            show_negative_inventory()

        elif choice == "3":
            add_inventory()

        elif choice == "4":
            category_sales()

        elif choice == "5":
            sales_percentage()

        elif choice == "6":
            financial_report()

        elif choice == "7":
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice. Please select 1-7.")


# -------------------- RUN PROGRAM --------------------

if __name__ == "__main__":
    main()
