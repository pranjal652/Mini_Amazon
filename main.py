from users import UserSystem
from products import ProductSystem
from cart import CartSystem
from orders import OrderSystem


def admin_menu(products):
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. List Products\n2. Add Product\n3. Update Product\n4. Back")
        choice = input("Choose: ").strip()

        if choice == "1":
            for p in products.list_products():
                print(f"[{p['product_id']}] {p['name']} - €{p['price']} | Stock: {p['stock']}")

        elif choice == "2":
            pid = input("Product ID: ").strip()
            name = input("Name: ").strip()
            try:
                price = float(input("Price: ").strip())
                stock = int(input("Stock: ").strip())
                success, message = products.add_product(pid, name, price, stock)
                print(message)
            except ValueError:
                print("Invalid price or stock value.")

        elif choice == "3":
            pid = input("Product ID to update: ").strip()
            product = products.get_product(pid)
            if not product:
                print("Product not found.")
                continue
            print(f"Current: {product['name']} | €{product['price']} | Stock: {product['stock']}")
            name = input("New name (leave blank to keep): ").strip() or None
            price_input = input("New price (leave blank to keep): ").strip()
            stock_input = input("New stock (leave blank to keep): ").strip()
            try:
                price = float(price_input) if price_input else None
                stock = int(stock_input) if stock_input else None
                success, message = products.update_product(pid, name, price, stock)
                print(message)
            except ValueError:
                print("Invalid price or stock value.")

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please enter 1-4.")


def main():
    users = UserSystem()
    products = ProductSystem()
    cart = CartSystem()
    orders = OrderSystem()

    current_user = None
    current_role = None

    while True:
        if not current_user:
            print("\n=== WELCOME TO MINI-AMAZON ===")
            print("1. Register\n2. Login\n3. Exit")
            choice = input("Choose: ").strip()

            if choice == "1":
                username = input("Username: ").strip()
                password = input("Password: ").strip()
                success, message = users.register(username, password)
                print(message)

            elif choice == "2":
                username = input("Username: ").strip()
                password = input("Password: ").strip()
                role = users.login(username, password)
                if role:
                    current_user = username
                    current_role = role
                    print(f"Login successful. Welcome, {username}!")
                    if role == "admin":
                        print("[Admin mode active]")
                else:
                    print("Invalid credentials. Please try again.")

            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

        elif current_role == "admin":
            admin_menu(products)
            current_user = None
            current_role = None

        else:
            print("\n=== STORE MENU ===")
            print("1. Browse Products\n2. Search Products\n3. View Product Details")
            print("4. Add to Cart\n5. Remove from Cart\n6. View Cart")
            print("7. Checkout\n8. Order History\n9. Logout")
            choice = input("Choose: ").strip()

            if choice == "1":
                print("\n--- All Products ---")
                all_products = products.list_products()
                if not all_products:
                    print("No products available.")
                else:
                    for p in all_products:
                        print(f"[{p['product_id']}] {p['name']} - €{p['price']:.2f} | Stock: {p['stock']}")

            elif choice == "2":
                keyword = input("Enter search keyword: ").strip()
                if not keyword:
                    print("Please enter a keyword.")
                else:
                    results = products.search_products(keyword)
                    if results:
                        print(f"\n--- Results for '{keyword}' ---")
                        for p in results:
                            print(f"[{p['product_id']}] {p['name']} - €{p['price']:.2f} | Stock: {p['stock']}")
                    else:
                        print("No products found.")

            elif choice == "3":
                pid = input("Enter Product ID to view: ").strip()
                product = products.get_product(pid)
                if not product:
                    print("Product not found.")
                else:
                    print(f"\n--- Product Details ---")
                    print(f"ID     : {product['product_id']}")
                    print(f"Name   : {product['name']}")
                    print(f"Price  : €{product['price']:.2f}")
                    print(f"Stock  : {product['stock']} available")

            elif choice == "4":
                pid = input("Enter Product ID to add: ").strip()
                product = products.get_product(pid)
                if not product:
                    print("Product not found.")
                elif product["stock"] == 0:
                    print("Sorry, this product is out of stock.")
                else:
                    try:
                        qty = int(input(f"Enter quantity (available: {product['stock']}): ").strip())
                        if qty > product["stock"]:
                            print(f"Not enough stock. Only {product['stock']} available.")
                        else:
                            success, message = cart.add_to_cart(current_user, pid, qty)
                            print(message)
                    except ValueError:
                        print("Invalid quantity. Please enter a whole number.")

            elif choice == "5":
                user_cart = cart.get_cart(current_user)
                if not user_cart:
                    print("Your cart is empty.")
                else:
                    pid = input("Enter Product ID to remove: ").strip()
                    if pid not in user_cart:
                        print("Item not found in cart.")
                    else:
                        print(f"Current quantity in cart: {user_cart[pid]}")
                        print("1. Remove completely\n2. Reduce quantity")
                        sub = input("Choose: ").strip()
                        if sub == "1":
                            cart.remove_from_cart(current_user, pid)
                            print("Item removed from cart.")
                        elif sub == "2":
                            try:
                                amount = int(input("Reduce by how many? ").strip())
                                if amount <= 0:
                                    print("Please enter a positive number.")
                                else:
                                    cart.reduce_quantity(current_user, pid, amount)
                                    print("Quantity updated.")
                            except ValueError:
                                print("Invalid number.")
                        else:
                            print("Invalid choice.")

            elif choice == "6":
                user_cart = cart.get_cart(current_user)
                if not user_cart:
                    print("Your cart is empty.")
                else:
                    print("\n--- Your Cart ---")
                    total = 0
                    for pid, qty in user_cart.items():
                        product = products.get_product(pid)
                        if product:
                            subtotal = qty * product["price"]
                            total += subtotal
                            print(f"[{pid}] {product['name']}")
                            print(f"      {qty} x €{product['price']:.2f} = €{subtotal:.2f}")
                    print(f"\nTotal: €{total:.2f}")

            elif choice == "7":
                user_cart = cart.get_cart(current_user)
                if not user_cart:
                    print("Your cart is empty. Nothing to checkout.")
                else:
                    total = 0
                    items = []
                    stock_ok = True

                    for pid, qty in user_cart.items():
                        product = products.get_product(pid)
                        if not product or qty > product["stock"]:
                            print(f"Stock issue with '{pid}'. Please update your cart.")
                            stock_ok = False
                            break
                        subtotal = qty * product["price"]
                        total += subtotal
                        items.append({
                            "product_id": pid,
                            "product_name": product["name"],
                            "qty": qty,
                            "unit_price": product["price"]
                        })

                    if stock_ok:
                        for item in items:
                            products.update_stock(item["product_id"], item["qty"])
                        order = orders.create_order(current_user, items, total)
                        cart.clear_cart(current_user)
                        print("\n=== ORDER CONFIRMED ===")
                        print(f"Order ID  : {order['order_id']}")
                        print(f"Date/Time : {order['timestamp']}")
                        print("-" * 30)
                        for item in items:
                            print(f"{item['product_name']} x{item['qty']} @ €{item['unit_price']:.2f} = €{item['qty']*item['unit_price']:.2f}")
                        print("-" * 30)
                        print(f"Total     : €{total:.2f}")
                        receipt_file = orders.export_receipt(order)
                        print(f"\nReceipt saved to: {receipt_file}")

            elif choice == "8":
                user_orders = orders.get_orders(current_user)
                if not user_orders:
                    print("You have no orders yet.")
                else:
                    print("\n--- Order History ---")
                    for o in user_orders:
                        print(f"\nOrder ID : {o['order_id']} | Date: {o['timestamp']} | Total: €{o['total']:.2f}")
                        for item in o["items"]:
                            name = item.get("product_name", item["product_id"])
                            print(f"  - {name} x{item['qty']} @ €{item['unit_price']:.2f}")

            elif choice == "9":
                current_user = None
                current_role = None
                print("Logged out successfully.")

            else:
                print("Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
