
import json
import os
from datetime import datetime

# ==========================================
# RETAIL STORE MANAGEMENT & POS SYSTEM
# ==========================================

DATA_FILE = "retail_store_data.json"
TAX_RATE = 0.06

# ==========================================
# DATA STORAGE
# ==========================================

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read saved data.")

    return {
        "products": {},
        "customers": {},
        "sales": []
    }


data = load_data()


def save_data():
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_number(message, minimum=0):
    while True:
        try:
            number = float(input(message))

            if number < minimum:
                print(f"Please enter a number of at least {minimum}.")
                continue

            return number

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_product_id():
    return input("Enter product ID: ").strip().upper()


def money(amount):
    return f"${amount:,.2f}"


# ==========================================
# CUSTOMER MANAGEMENT
# ==========================================

def add_customer():
    print("\n========== ADD CUSTOMER ==========")

    customer_id = input("Enter customer ID: ").strip().upper()

    if not customer_id:
        print("Customer ID cannot be empty.")
        return

    if customer_id in data["customers"]:
        print("Customer already exists.")
        return

    name = input("Enter customer name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    data["customers"][customer_id] = {
        "name": name,
        "phone": phone,
        "email": email,
        "points": 0,
        "total_spent": 0
    }

    save_data()

    print("\nCustomer successfully added!")
    print("Customer ID:", customer_id)


def view_customers():
    print("\n========== CUSTOMER LIST ==========")

    if not data["customers"]:
        print("No customers registered.")
        return

    for customer_id, customer in data["customers"].items():
        print("--------------------------------")
        print("Customer ID:", customer_id)
        print("Name:", customer["name"])
        print("Phone:", customer["phone"])
        print("Email:", customer["email"])
        print("Rewards Points:", customer["points"])
        print("Lifetime Spending:", money(customer["total_spent"]))


def customer_rewards():
    print("\n========== CUSTOMER REWARDS ==========")

    customer_id = input("Enter customer ID: ").strip().upper()

    customer = data["customers"].get(customer_id)

    if not customer:
        print("Customer not found.")
        return

    print("\nCustomer:", customer["name"])
    print("Available Points:", customer["points"])

    # 100 points = $1 discount
    reward_value = customer["points"] / 100

    print("Reward Value:", money(reward_value))
    print("Lifetime Spending:", money(customer["total_spent"]))


# ==========================================
# INVENTORY MANAGEMENT
# ==========================================

def add_product():
    print("\n========== ADD NEW PRODUCT ==========")

    product_id = get_product_id()

    if not product_id:
        print("Product ID cannot be empty.")
        return

    if product_id in data["products"]:
        print("Product already exists. Use restock instead.")
        return

    name = input("Enter product name: ").strip()

    if not name:
        print("Product name cannot be empty.")
        return

    category = input("Enter category: ").strip()

    price = get_number("Enter regular price: $", 0.01)
    quantity = int(get_number("Enter starting quantity: ", 0))

    data["products"][product_id] = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "sale_percent": 0
    }

    save_data()

    print("\nProduct successfully added!")


def view_inventory():
    print("\n========== INVENTORY ==========")

    if not data["products"]:
        print("No products available.")
        return

    for product_id, product in data["products"].items():

        price = product["price"]
        sale = product["sale_percent"]

        sale_price = price * (1 - sale / 100)

        print("\n--------------------------------")
        print("Product ID:", product_id)
        print("Product:", product["name"])
        print("Category:", product["category"])
        print("Regular Price:", money(price))

        if sale > 0:
            print("Sale:", str(sale) + "% OFF")
            print("Sale Price:", money(sale_price))

        print("Quantity:", product["quantity"])

        if product["quantity"] <= 0:
            print("STATUS: OUT OF STOCK")
        elif product["quantity"] <= 5:
            print("STATUS: LOW INVENTORY")
        else:
            print("STATUS: IN STOCK")


def restock_product():
    print("\n========== RESTOCK INVENTORY ==========")

    product_id = get_product_id()

    if product_id not in data["products"]:
        print("Product not found.")
        return

    product = data["products"][product_id]

    print("Product:", product["name"])
    print("Current Quantity:", product["quantity"])

    quantity = int(get_number("Enter quantity to add: ", 1))

    product["quantity"] += quantity

    save_data()

    print("\nInventory successfully updated!")
    print("New Quantity:", product["quantity"])


def update_product_price():
    print("\n========== UPDATE PRODUCT PRICE ==========")

    product_id = get_product_id()

    if product_id not in data["products"]:
        print("Product not found.")
        return

    product = data["products"][product_id]

    print("Current Price:", money(product["price"]))

    new_price = get_number("Enter new regular price: $", 0.01)

    product["price"] = new_price

    save_data()

    print("Price successfully updated.")


# ==========================================
# PRODUCT SALES AND DISCOUNTS
# ==========================================

def put_product_on_sale():
    print("\n========== PRODUCT SALE ==========")

    product_id = get_product_id()

    if product_id not in data["products"]:
        print("Product not found.")
        return

    product = data["products"][product_id]

    print("Product:", product["name"])
    print("Regular Price:", money(product["price"]))

    discount = get_number("Enter sale percentage (0-100): ", 0)

    if discount > 100:
        print("Discount cannot exceed 100%.")
        return

    product["sale_percent"] = discount

    save_data()

    sale_price = product["price"] * (1 - discount / 100)

    print("\nSale successfully updated!")
    print("Discount:", str(discount) + "%")
    print("New Sale Price:", money(sale_price))


def remove_product_sale():
    print("\n========== REMOVE PRODUCT SALE ==========")

    product_id = get_product_id()

    if product_id not in data["products"]:
        print("Product not found.")
        return

    data["products"][product_id]["sale_percent"] = 0

    save_data()

    print("Sale removed. Regular price restored.")


# ==========================================
# POINT OF SALE / CHECKOUT
# ==========================================

def checkout():

    print("\n========== CUSTOMER CHECKOUT ==========")

    if not data["products"]:
        print("No products available.")
        return

    customer_id = input(
        "Enter customer ID (or press Enter for walk-in): "
    ).strip().upper()

    customer = None

    if customer_id:
        customer = data["customers"].get(customer_id)

        if not customer:
            print("Customer not found. Proceeding as walk-in.")
            customer_id = ""

    cart = {}

    # --------------------------
    # ADD ITEMS TO CART
    # --------------------------

    while True:

        product_id = get_product_id()

        if product_id not in data["products"]:
            print("Product not found.")
        else:
            product = data["products"][product_id]

            print("\nProduct:", product["name"])
            print("Available:", product["quantity"])

            if product["quantity"] <= 0:
                print("This product is out of stock.")

            else:
                quantity = int(
                    get_number("Enter quantity: ", 1)
                )

                already_added = cart.get(product_id, 0)

                if quantity + already_added > product["quantity"]:
                    print("Not enough inventory available.")

                else:
                    cart[product_id] = already_added + quantity
                    print("Product added to cart!")

        choice = input(
            "\nAdd another product? (y/n): "
        ).strip().lower()

        if choice != "y":
            break

    if not cart:
        print("Cart is empty. Checkout cancelled.")
        return

    # --------------------------
    # CALCULATE SUBTOTAL
    # --------------------------

    subtotal = 0
    product_discount = 0

    print("\n========== SHOPPING CART ==========")

    for product_id, quantity in cart.items():

        product = data["products"][product_id]

        regular_price = product["price"]
        sale_percent = product["sale_percent"]

        sale_price = regular_price * (
            1 - sale_percent / 100
        )

        original_total = regular_price * quantity
        final_total = sale_price * quantity

        subtotal += final_total
        product_discount += original_total - final_total

        print("\n", product["name"])
        print("Quantity:", quantity)
        print("Regular Price:", money(regular_price))
        print("Sale Price:", money(sale_price))
        print("Total:", money(final_total))

    print("\nRegular Subtotal:", money(subtotal + product_discount))
    print("Product Sale Savings:", money(product_discount))
    print("Subtotal After Sales:", money(subtotal))

    # --------------------------
    # ADD CHECKOUT DISCOUNT
    # --------------------------

    discount_percent = get_number(
        "\nEnter additional checkout discount % (0 if none): ",
        0
    )

    if discount_percent > 100:
        print("Discount cannot exceed 100%.")
        return

    additional_discount = subtotal * discount_percent / 100

    discounted_subtotal = subtotal - additional_discount

    # --------------------------
    # REDEEM REWARDS
    # --------------------------

    redeemed_points = 0
    reward_discount = 0

    if customer:

        print("\n========== REWARDS ==========")
        print("Customer:", customer["name"])
        print("Available Points:", customer["points"])
        print("100 points = $1 discount")

        redeem = input(
            "Would you like to redeem rewards? (y/n): "
        ).strip().lower()

        if redeem == "y":

            available_points = customer["points"]

            max_points = int(
                discounted_subtotal * 100
            )

            max_points = min(
                available_points,
                max_points
            )

            max_points = (max_points // 100) * 100

            if max_points > 0:

                print("Maximum redeemable points:", max_points)

                redeemed_points = int(
                    get_number(
                        "Enter points to redeem (multiples of 100): ",
                        0
                    )
                )

                if redeemed_points % 100 != 0:
                    print("Points must be in multiples of 100.")
                    redeemed_points = 0

                elif redeemed_points > max_points:
                    print("Not enough eligible points.")
                    redeemed_points = 0

                reward_discount = redeemed_points / 100

    # --------------------------
    # TAX AND FINAL TOTAL
    # --------------------------

    amount_before_tax = (
        discounted_subtotal - reward_discount
    )

    tax = amount_before_tax * TAX_RATE

    final_total = amount_before_tax + tax

    # --------------------------
    # CONFIRM PAYMENT
    # --------------------------

    print("\n========== FINAL BILL ==========")

    print("Subtotal After Product Sales:", money(subtotal))
    print("Additional Discount:", money(additional_discount))
    print("Rewards Discount:", money(reward_discount))
    print("Tax:", money(tax))
    print("FINAL TOTAL:", money(final_total))

    confirm = input(
        "\nConfirm payment? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("Checkout cancelled. Inventory unchanged.")
        return

    # --------------------------
    # UPDATE INVENTORY
    # --------------------------

    for product_id, quantity in cart.items():
        data["products"][product_id]["quantity"] -= quantity

    # --------------------------
    # UPDATE CUSTOMER REWARDS
    # --------------------------

    earned_points = 0

    if customer:

        customer["points"] -= redeemed_points

        # Earn 1 point per whole dollar spent before tax
        earned_points = int(amount_before_tax)

        customer["points"] += earned_points

        customer["total_spent"] += final_total

    # --------------------------
    # SAVE TRANSACTION
    # --------------------------

    sale_record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "customer_id": customer_id if customer else "WALK-IN",
        "items": cart,
        "subtotal": round(subtotal, 2),
        "product_savings": round(product_discount, 2),
        "additional_discount": round(additional_discount, 2),
        "reward_discount": round(reward_discount, 2),
        "tax": round(tax, 2),
        "total": round(final_total, 2),
        "earned_points": earned_points,
        "redeemed_points": redeemed_points
    }

    data["sales"].append(sale_record)

    save_data()

    # --------------------------
    # PRINT RECEIPT
    # --------------------------

    print("\n")
    print("=" * 40)
    print("             RETAIL STORE")
    print("=" * 40)

    print("Date:", sale_record["date"])

    if customer:
        print("Customer:", customer["name"])
    else:
        print("Customer: Walk-in")

    print("-" * 40)

    for product_id, quantity in cart.items():

        product = data["products"][product_id]

        price = product["price"] * (
            1 - product["sale_percent"] / 100
        )

        print(product["name"])
        print(quantity, "x", money(price))
        print("Total:", money(quantity * price))

    print("-" * 40)

    print("Subtotal:", money(subtotal))
    print("Product Savings:", money(product_discount))
    print("Checkout Discount:", money(additional_discount))
    print("Rewards Discount:", money(reward_discount))
    print("Tax:", money(tax))

    print("=" * 40)
    print("TOTAL PAID:", money(final_total))
    print("=" * 40)

    if customer:
        print("Points Redeemed:", redeemed_points)
        print("Points Earned:", earned_points)
        print("New Points Balance:", customer["points"])

    print("\nThank you for shopping with us!")

    print("=" * 40)


# ==========================================
# SALES REPORTS
# ==========================================

def sales_report():

    print("\n========== SALES REPORT ==========")

    if not data["sales"]:
        print("No sales transactions found.")
        return

    total_revenue = sum(
        sale["total"] for sale in data["sales"]
    )

    total_transactions = len(data["sales"])

    total_items = sum(
        sum(sale["items"].values())
        for sale in data["sales"]
    )

    total_rewards = sum(
        sale["earned_points"]
        for sale in data["sales"]
    )

    print("Total Transactions:", total_transactions)
    print("Total Items Sold:", total_items)
    print("Total Revenue:", money(total_revenue))
    print("Rewards Points Issued:", total_rewards)

    print("\n========== TRANSACTION HISTORY ==========")

    for index, sale in enumerate(data["sales"], start=1):

        print("\nTransaction:", index)
        print("Date:", sale["date"])
        print("Customer:", sale["customer_id"])
        print("Total:", money(sale["total"]))


# ==========================================
# CATEGORY SALES REPORT
# ==========================================

def category_sales_report():

    print("\n========== CATEGORY SALES ==========")

    category_sales = {}

    for sale in data["sales"]:

        for product_id, quantity in sale["items"].items():

            product = data["products"].get(product_id)

            if not product:
                continue

            category = product["category"]

            unit_price = product["price"] * (
                1 - product["sale_percent"] / 100
            )

            category_sales[category] = (
                category_sales.get(category, 0)
                + unit_price * quantity
            )

    if not category_sales:
        print("No category sales available.")
        return

    for category, amount in sorted(
        category_sales.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(category, ":", money(amount))

    highest_category = max(
        category_sales,
        key=category_sales.get
    )

    print("\nHighest Selling Category:", highest_category)
    print("Category Revenue:", money(category_sales[highest_category]))


# ==========================================
# LOW INVENTORY REPORT
# ==========================================

def low_inventory_report():

    print("\n========== LOW INVENTORY REPORT ==========")

    found = False

    for product_id, product in data["products"].items():

        if product["quantity"] <= 5:

            found = True

            print("\nProduct:", product["name"])
            print("Product ID:", product_id)
            print("Remaining Stock:", product["quantity"])

    if not found:
        print("All products have sufficient inventory.")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    while True:

        print("\n")
        print("=" * 45)
        print("       RETAIL STORE MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Customer")
        print("2. View Customers")
        print("3. Check Customer Rewards")
        print("4. Add New Product")
        print("5. View Inventory")
        print("6. Restock Inventory")
        print("7. Update Product Price")
        print("8. Put Product on Sale")
        print("9. Remove Product Sale")
        print("10. Customer Checkout / POS")
        print("11. Sales Report")
        print("12. Category Sales Report")
        print("13. Low Inventory Report")
        print("14. Exit")

        print("=" * 45)

        choice = input("Select an option (1-14): ").strip()

        if choice == "1":
            add_customer()

        elif choice == "2":
            view_customers()

        elif choice == "3":
            customer_rewards()

        elif choice == "4":
            add_product()

        elif choice == "5":
            view_inventory()

        elif choice == "6":
            restock_product()

        elif choice == "7":
            update_product_price()

        elif choice == "8":
            put_product_on_sale()

        elif choice == "9":
            remove_product_sale()

        elif choice == "10":
            checkout()

        elif choice == "11":
            sales_report()

        elif choice == "12":
            category_sales_report()

        elif choice == "13":
            low_inventory_report()

        elif choice == "14":
            save_data()
            print("\nData saved successfully.")
            print("Thank you for using the Retail Store System!")
            break

        else:
            print("Invalid option. Please select 1-14.")


# ==========================================
# START PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
