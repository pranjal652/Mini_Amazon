# Mini-Amazon E-Commerce System

A console-based e-commerce application built with Python.

## How to Run

1. Make sure Python 3 is installed.
2. Place all files in the same folder.
3. Run the program:

```
python main.py
```

No external libraries are required.

## Login Credentials

**Admin account:**
- Username: `admin`
- Password: `admin123`

**Register** a new user account from the welcome menu.

## File Structure

```
project/
│
├── main.py          # Program entry point and menus
├── users.py         # User registration and login
├── products.py      # Product catalog management
├── cart.py          # Shopping cart functionality
├── orders.py        # Order creation and history
├── storage.py       # Reads and writes JSON files
│
├── users.json       # Stored user accounts
├── products.json    # Product catalog
├── carts.json       # Shopping carts per user
├── orders.json      # Order history
│
└── README.md
```

## Features Implemented

### User System
- User registration with unique username and minimum 6-character password
- Secure login with SHA-256 password hashing
- Admin mode with separate login

### Product Catalog
- Browse all products
- Search products by name (case-insensitive)
- View individual product details
- Stock validation before adding to cart

### Cart System
- Add items to cart (with stock validation)
- Remove items completely OR reduce quantity
- View cart with product name, quantity, unit price, and subtotal
- Persistent cart storage

### Checkout
- Re-validates stock before placing order
- Deducts purchased quantities from stock
- Generates a full order receipt (printed + saved to .txt file)
- Clears cart after successful checkout

### Order History
- View all past orders with product names, quantities, and totals

### Admin Mode
- Add new products
- Update existing product name, price, or stock

## How Data is Stored

All data is stored in JSON files and updated automatically as the program runs:

| File | Contents |
|---|---|
| `users.json` | Registered user accounts (passwords hashed) |
| `products.json` | Product catalog with stock levels |
| `carts.json` | Shopping carts mapped to each user |
| `orders.json` | Full order history |

The `storage.py` module handles all reading and writing to these files.

## Bonus Features Implemented
- Password hashing with `hashlib` (SHA-256)
- Admin mode to add and update products
- Receipt export to `.txt` file after each order

## Known Limitations
- No multi-user session support (one user at a time)
- Admin password is hardcoded (for demo purposes)
- No discount codes or shipping cost calculation
