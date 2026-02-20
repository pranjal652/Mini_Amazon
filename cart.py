from storage import Storage


class CartSystem:
    def __init__(self):
        self.filename = "carts.json"
        self.carts = Storage.load(self.filename, {})

    def add_to_cart(self, username, product_id, quantity):
        if quantity <= 0:
            return False, "Quantity must be greater than zero."
        user_cart = self.carts.get(username, {})
        user_cart[product_id] = user_cart.get(product_id, 0) + quantity
        self.carts[username] = user_cart
        Storage.save(self.filename, self.carts)
        return True, "Item added to cart."

    def remove_from_cart(self, username, product_id):
        if username in self.carts and product_id in self.carts[username]:
            del self.carts[username][product_id]
            Storage.save(self.filename, self.carts)
            return True
        return False

    def reduce_quantity(self, username, product_id, amount):
        if username in self.carts and product_id in self.carts[username]:
            current = self.carts[username][product_id]
            if amount >= current:
                del self.carts[username][product_id]
            else:
                self.carts[username][product_id] = current - amount
            Storage.save(self.filename, self.carts)
            return True
        return False

    def get_cart(self, username):
        return self.carts.get(username, {})

    def clear_cart(self, username):
        self.carts[username] = {}
        Storage.save(self.filename, self.carts)
