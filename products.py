from storage import Storage


class ProductSystem:
    def __init__(self):
        self.filename = "products.json"
        default_products = [
            {"product_id": "P1001", "name": "USB-C Cable", "price": 9.99, "stock": 30},
            {"product_id": "P1002", "name": "Wireless Mouse", "price": 19.99, "stock": 15},
        ]
        self.products = Storage.load(self.filename, default_products)

    def list_products(self):
        return self.products

    def search_products(self, keyword):
        return [p for p in self.products if keyword.lower() in p["name"].lower()]

    def get_product(self, product_id):
        for product in self.products:
            if product["product_id"] == product_id:
                return product
        return None

    def update_stock(self, product_id, quantity):
        product = self.get_product(product_id)
        if product:
            product["stock"] -= quantity
            Storage.save(self.filename, self.products)

    def add_product(self, product_id, name, price, stock):
        if self.get_product(product_id):
            return False, "Product ID already exists."
        self.products.append({
            "product_id": product_id,
            "name": name,
            "price": price,
            "stock": stock
        })
        Storage.save(self.filename, self.products)
        return True, "Product added."

    def update_product(self, product_id, name=None, price=None, stock=None):
        product = self.get_product(product_id)
        if not product:
            return False, "Product not found."
        if name:
            product["name"] = name
        if price is not None:
            product["price"] = price
        if stock is not None:
            product["stock"] = stock
        Storage.save(self.filename, self.products)
        return True, "Product updated."
