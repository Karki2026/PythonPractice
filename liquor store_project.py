
# ======================================
# LIQUOR STORE SALES ANALYTICS SYSTEM
# ======================================

# Sample sales transactions

sales = [
    {"customer": "John", "product": "Bud Light",
     "category": "Beer", "quantity": 5, "price": 20},

    {"customer": "Mike", "product": "Titos Vodka",
     "category": "Liquor", "quantity": 2, "price": 30},

    {"customer": "John", "product": "Corona",
     "category": "Beer", "quantity": 3, "price": 18},

    {"customer": "David", "product": "Jack Daniels",
     "category": "Liquor", "quantity": 4, "price": 35},

    {"customer": "Sarah", "product": "Bud Light",
     "category": "Beer", "quantity": 10, "price": 20},

    {"customer": "Mike", "product": "Corona",
     "category": "Beer", "quantity": 6, "price": 18}
]


# 1. Calculate total store revenue

def total_revenue():

    total = 0

    for sale in sales:
        total += sale["quantity"] * sale["price"]

    print("Total Revenue: $", total)


# 2. Find best-selling products

def best_selling_products():

    product_sales = {}

    for sale in sales:

        product = sale["product"]
        quantity = sale["quantity"]

        if product in product_sales:
            product_sales[product] += quantity
        else:
            product_sales[product] = quantity

    print("\n===== BEST SELLING PRODUCTS =====")

    for product, quantity in sorted(
        product_sales.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(product, ":", quantity, "units")


# 3. Calculate average selling price per unit

def average_item_price():

    total_sales = 0
    total_quantity = 0

    for sale in sales:

        total_sales += sale["quantity"] * sale["price"]
        total_quantity += sale["quantity"]

    if total_quantity > 0:
        average = total_sales / total_quantity
        print("\nAverage Selling Price: $", round(average, 2))
    else:
        print("No sales available.")


# 4. Find highest-spending customer

def highest_spending_customer():

    customer_spending = {}

    for sale in sales:

        customer = sale["customer"]
        amount = sale["quantity"] * sale["price"]

        if customer in customer_spending:
            customer_spending[customer] += amount
        else:
            customer_spending[customer] = amount

    highest_customer = max(
        customer_spending,
        key=customer_spending.get
    )

    print("\n===== TOP SPENDING CUSTOMER =====")
    print("Customer:", highest_customer)
    print("Total Spent: $", customer_spending[highest_customer])


# 5. Show spending by every customer

def customer_spending_report():

    customer_spending = {}

    for sale in sales:

        customer = sale["customer"]
        amount = sale["quantity"] * sale["price"]

        if customer in customer_spending:
            customer_spending[customer] += amount
        else:
            customer_spending[customer] = amount

    print("\n===== CUSTOMER SPENDING =====")

    for customer, amount in sorted(
        customer_spending.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(customer, ": $", amount)


# 6. Revenue by category

def category_revenue():

    categories = {}

    for sale in sales:

        category = sale["category"]
        amount = sale["quantity"] * sale["price"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    print("\n===== CATEGORY REVENUE =====")

    for category, amount in categories.items():
        print(category, ": $", amount)


# 7. Main menu

def main():

    while True:

        print("\n===== LIQUOR STORE ANALYTICS =====")
        print("1. Total Revenue")
        print("2. Best Selling Products")
        print("3. Average Item Price")
        print("4. Highest Spending Customer")
        print("5. Customer Spending Report")
        print("6. Revenue by Category")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            total_revenue()

        elif choice == "2":
            best_selling_products()

        elif choice == "3":
            average_item_price()

        elif choice == "4":
            highest_spending_customer()

        elif choice == "5":
            customer_spending_report()

        elif choice == "6":
            category_revenue()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


main()
