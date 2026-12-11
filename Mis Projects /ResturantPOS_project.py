
import sqlite3
from datetime import datetime

DB_NAME = "restaurant_pos.db"
TAX_RATE = 0.06


# ==========================================
# 1. DATABASE CONNECTION
# ==========================================

def connect_db():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            category TEXT,
            price REAL,
            stock INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_date TEXT,
            subtotal REAL,
            tax REAL,
            total REAL,
            payment_method TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            item_name TEXT,
            quantity INTEGER,
            price REAL,
            total REAL
        )
    """)

    conn.commit()

    # Insert sample menu only when database is empty
    cursor.execute("SELECT COUNT(*) FROM menu")

    if cursor.fetchone()[0] == 0:
        sample_menu = [
            ("Cheeseburger", "Food", 12.99, 50),
            ("Chicken Burger", "Food", 11.99, 40),
            ("French Fries", "Sides", 4.99, 100),
            ("Chicken Wings", "Food", 10.99, 60),
            ("Pizza", "Food", 15.99, 30),
            ("Caesar Salad", "Food", 9.99, 25),
            ("Coke", "Drinks", 2.49, 100),
            ("Sprite", "Drinks", 2.49, 100),
            ("Water", "Drinks", 1.50, 100),
            ("Chocolate Cake", "Dessert", 5.99, 20)
        ]

        cursor.executemany("""
            INSERT INTO menu (name, category, price, stock)
            VALUES (?, ?, ?, ?)
        """, sample_menu)

    conn.commit()
    conn.close()


# ==========================================
# 2. DISPLAY RESTAURANT MENU
# ==========================================

def show_menu():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, category, price, stock
        FROM menu
        ORDER BY category, name
    """)

    items = cursor.fetchall()

    print("\n========== RESTAURANT MENU ==========")

    print(f"{'ID':<5}{'ITEM':<22}{'CATEGORY':<12}{'PRICE':<10}{'STOCK'}")
    print("-" * 65)

    for item in items:
        print(
            f"{item[0]:<5}"
            f"{item[1]:<22}"
            f"{item[2]:<12}"
            f"${item[3]:<9.2f}"
            f"{item[4]}"
        )

    conn.close()


# ==========================================
# 3. TAKE CUSTOMER ORDER
# ==========================================

def take_order():

    cart = {}

    while True:

        show_menu()

        print("\n1. Add item")
        print("2. View cart")
        print("3. Remove item")
        print("4. Checkout")
        print("5. Cancel order")

        choice = input("\nChoose an option: ")

        if choice == "1":

            try:
                item_id = int(input("Enter item ID: "))
                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                    continue

            except ValueError:
                print("Please enter valid numbers.")
                continue

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, name, price, stock
                FROM menu
                WHERE id = ?
            """, (item_id,))

            item = cursor.fetchone()
            conn.close()

            if item is None:
                print("Item not found.")
                continue

            item_id, name, price, stock = item

            already_ordered = cart.get(item_id, {}).get("quantity", 0)

            if quantity + already_ordered > stock:
                print("Not enough inventory available!")
                continue

            if item_id in cart:
                cart[item_id]["quantity"] += quantity
            else:
                cart[item_id] = {
                    "name": name,
                    "price": price,
                    "quantity": quantity
                }

            print(f"{quantity} x {name} added to cart.")

        elif choice == "2":

            view_cart(cart)

        elif choice == "3":

            try:
                item_id = int(input("Enter item ID to remove: "))
            except ValueError:
                print("Invalid ID.")
                continue

            if item_id in cart:
                del cart[item_id]
                print("Item removed.")
            else:
                print("Item is not in cart.")

        elif choice == "4":

            if not cart:
                print("Your cart is empty.")
                continue

            checkout(cart)
            break

        elif choice == "5":

            print("Order cancelled.")
            break

        else:
            print("Invalid option.")


# ==========================================
# 4. VIEW SHOPPING CART
# ==========================================

def view_cart(cart):

    print("\n========== CUSTOMER CART ==========")

    if not cart:
        print("Cart is empty.")
        return

    subtotal = 0

    for item_id, item in cart.items():

        total = item["price"] * item["quantity"]
        subtotal += total

        print(
            f"{item['name']} | "
            f"Qty: {item['quantity']} | "
            f"${item['price']:.2f} | "
            f"Total: ${total:.2f}"
        )

    print("-" * 40)
    print(f"Subtotal: ${subtotal:.2f}")


# ==========================================
# 5. CHECKOUT AND PAYMENT
# ==========================================

def checkout(cart):

    subtotal = sum(
        item["price"] * item["quantity"]
        for item in cart.values()
    )

    tax = round(subtotal * TAX_RATE, 2)
    total = round(subtotal + tax, 2)

    print("\n========== CHECKOUT ==========")

    view_cart(cart)

    print(f"\nSubtotal: ${subtotal:.2f}")
    print(f"Tax (6%): ${tax:.2f}")
    print(f"TOTAL: ${total:.2f}")

    print("\nPayment Method")
    print("1. Cash")
    print("2. Card")

    payment_choice = input("Choose payment method: ")

    if payment_choice == "1":
        payment_method = "Cash"

    elif payment_choice == "2":
        payment_method = "Card"

    else:
        print("Invalid payment method.")
        return

    cash_received = None
    change = 0

    if payment_method == "Cash":

        try:
            cash_received = float(input("Enter cash received: $"))

            if cash_received < total:
                print("Insufficient payment. Checkout cancelled.")
                return

            change = round(cash_received - total, 2)

        except ValueError:
            print("Invalid payment amount.")
            return

    # Recheck stock and save everything in one transaction
    conn = connect_db()

    try:
        cursor = conn.cursor()

        for item_id, item in cart.items():

            cursor.execute("""
                SELECT stock
                FROM menu
                WHERE id = ?
            """, (item_id,))

            result = cursor.fetchone()

            if result is None or result[0] < item["quantity"]:
                raise ValueError(
                    f"Insufficient stock for {item['name']}."
                )

        order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO orders
            (order_date, subtotal, tax, total, payment_method)
            VALUES (?, ?, ?, ?, ?)
        """, (order_date, subtotal, tax, total, payment_method))

        order_id = cursor.lastrowid

        for item_id, item in cart.items():

            item_total = item["price"] * item["quantity"]

            cursor.execute("""
                INSERT INTO order_items
                (order_id, item_name, quantity, price, total)
                VALUES (?, ?, ?, ?, ?)
            """, (
                order_id,
                item["name"],
                item["quantity"],
                item["price"],
                item_total
            ))

            cursor.execute("""
                UPDATE menu
                SET stock = stock - ?
                WHERE id = ?
            """, (item["quantity"], item_id))

        conn.commit()

        print("\nPayment successful!")
        print_receipt(
            order_id, cart, subtotal, tax, total,
            payment_method, cash_received, change
        )

    except (ValueError, sqlite3.Error) as error:

        conn.rollback()
        print("Checkout failed:", error)

    finally:
        conn.close()


# ==========================================
# 6. GENERATE CUSTOMER RECEIPT
# ==========================================

def print_receipt(
    order_id, cart, subtotal, tax, total,
    payment_method, cash_received, change
):

    print("\n")
    print("=" * 42)
    print("          RESTAURANT RECEIPT")
    print("=" * 42)

    print(f"Order Number: {order_id}")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    print("-" * 42)

    for item in cart.values():

        item_total = item["price"] * item["quantity"]

        print(f"{item['name']}")
        print(
            f"  {item['quantity']} x ${item['price']:.2f}"
            f" = ${item_total:.2f}"
        )

    print("-" * 42)

    print(f"Subtotal:       ${subtotal:.2f}")
    print(f"Tax:            ${tax:.2f}")
    print(f"TOTAL:          ${total:.2f}")
    print(f"Payment:        {payment_method}")

    if cash_received is not None:
        print(f"Cash received:  ${cash_received:.2f}")
        print(f"Change:         ${change:.2f}")

    print("=" * 42)
    print("       THANK YOU FOR VISITING!")
    print("=" * 42)


# ==========================================
# 7. ADD NEW MENU ITEM
# ==========================================

def add_menu_item():

    print("\n========== ADD MENU ITEM ==========")

    name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()

    if not name or not category:
        print("Name and category are required.")
        return

    try:
        price = float(input("Enter price: $"))
        stock = int(input("Enter inventory quantity: "))

        if price < 0 or stock < 0:
            print("Price and stock cannot be negative.")
            return

    except ValueError:
        print("Invalid price or quantity.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO menu (name, category, price, stock)
            VALUES (?, ?, ?, ?)
        """, (name, category, price, stock))

        conn.commit()
        print("New menu item added successfully!")

    except sqlite3.IntegrityError:
        print("An item with this name already exists.")

    finally:
        conn.close()


# ==========================================
# 8. UPDATE INVENTORY
# ==========================================

def update_inventory():

    show_menu()

    try:
        item_id = int(input("\nEnter item ID: "))
        quantity = int(input("Enter quantity to add: "))

        if quantity <= 0:
            print("Enter a positive quantity.")
            return

    except ValueError:
        print("Invalid input.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE menu
        SET stock = stock + ?
        WHERE id = ?
    """, (quantity, item_id))

    if cursor.rowcount == 0:
        print("Item not found.")
    else:
        conn.commit()
        print("Inventory updated successfully!")

    conn.close()


# ==========================================
# 9. DAILY SALES REPORT
# ==========================================

def daily_sales_report():

    today = datetime.now().strftime("%Y-%m-%d")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            COALESCE(SUM(subtotal), 0),
            COALESCE(SUM(tax), 0),
            COALESCE(SUM(total), 0)
        FROM orders
        WHERE order_date LIKE ?
    """, (today + "%",))

    result = cursor.fetchone()

    order_count, subtotal, tax, revenue = result

    print("\n========== DAILY SALES REPORT ==========")

    print(f"Date: {today}")
    print(f"Total Orders: {order_count}")
    print(f"Subtotal Sales: ${subtotal:.2f}")
    print(f"Tax Collected: ${tax:.2f}")
    print(f"Total Revenue: ${revenue:.2f}")

    cursor.execute("""
        SELECT payment_method, SUM(total)
        FROM orders
        WHERE order_date LIKE ?
        GROUP BY payment_method
    """, (today + "%",))

    print("\nPayment Breakdown:")

    for method, amount in cursor.fetchall():
        print(f"{method}: ${amount:.2f}")

    conn.close()


# ==========================================
# 10. TOP-SELLING ITEMS
# ==========================================

def top_selling_items():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            item_name,
            SUM(quantity) AS units_sold,
            SUM(total) AS sales
        FROM order_items
        GROUP BY item_name
        ORDER BY units_sold DESC
    """)

    results = cursor.fetchall()

    print("\n========== TOP-SELLING ITEMS ==========")

    if not results:
        print("No sales recorded yet.")

    else:
        print(f"{'ITEM':<22}{'UNITS SOLD':<15}{'SALES'}")
        print("-" * 50)

        for name, quantity, sales in results:
            print(f"{name:<22}{quantity:<15}${sales:.2f}")

    conn.close()


# ==========================================
# 11. ORDER HISTORY
# ==========================================

def order_history():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, order_date, total, payment_method
        FROM orders
        ORDER BY id DESC
    """)

    results = cursor.fetchall()

    print("\n========== ORDER HISTORY ==========")

    if not results:
        print("No orders found.")

    for order in results:

        print(
            f"Order #{order[0]} | "
            f"{order[1]} | "
            f"${order[2]:.2f} | "
            f"{order[3]}"
        )

    conn.close()


# ==========================================
# 12. MAIN POS SYSTEM
# ==========================================

def main():

    create_tables()

    while True:

        print("\n")
        print("=" * 45)
        print("          RESTAURANT POS SYSTEM")
        print("=" * 45)

        print("1. View Restaurant Menu")
        print("2. Take Customer Order")
        print("3. Add New Menu Item")
        print("4. Update Inventory")
        print("5. Daily Sales Report")
        print("6. Top-Selling Items")
        print("7. Order History")
        print("8. Exit")

        print("=" * 45)

        choice = input("Select an option: ")

        if choice == "1":
            show_menu()

        elif choice == "2":
            take_order()

        elif choice == "3":
            add_menu_item()

        elif choice == "4":
            update_inventory()

        elif choice == "5":
            daily_sales_report()

        elif choice == "6":
            top_selling_items()

        elif choice == "7":
            order_history()

        elif choice == "8":
            print("Thank you for using Restaurant POS!")
            break

        else:
            print("Invalid selection. Try again.")


# ==========================================
# RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
