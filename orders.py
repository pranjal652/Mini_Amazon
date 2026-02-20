import datetime
import os
from storage import Storage


class OrderSystem:
    def __init__(self):
        self.filename = "orders.json"
        self.orders = Storage.load(self.filename, [])

    def generate_order_id(self):
        return f"O{len(self.orders) + 1:04d}"

    def create_order(self, username, items, total):
        order = {
            "order_id": self.generate_order_id(),
            "username": username,
            "items": items,
            "total": total,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.orders.append(order)
        Storage.save(self.filename, self.orders)
        return order

    def get_orders(self, username):
        return [o for o in self.orders if o["username"] == username]

    def export_receipt(self, order):
        filename = f"receipt_{order['order_id']}.txt"
        with open(filename, "w") as f:
            f.write("=" * 40 + "\n")
            f.write("         ORDER RECEIPT\n")
            f.write("=" * 40 + "\n")
            f.write(f"Order ID  : {order['order_id']}\n")
            f.write(f"Username  : {order['username']}\n")
            f.write(f"Date/Time : {order['timestamp']}\n")
            f.write("-" * 40 + "\n")
            for item in order["items"]:
                name = item.get("product_name", item["product_id"])
                subtotal = item["qty"] * item["unit_price"]
                f.write(f"{name}\n")
                f.write(f"  {item['qty']} x €{item['unit_price']:.2f} = €{subtotal:.2f}\n")
            f.write("-" * 40 + "\n")
            f.write(f"TOTAL     : €{order['total']:.2f}\n")
            f.write("=" * 40 + "\n")
        return filename
