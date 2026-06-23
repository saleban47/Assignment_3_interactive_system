# ============================================================
#   AMAZON SHOPPING CART SIMULATOR
#   LDCW6123 - Fundamentals of Digital Competence
#   Interactive Program - Part 2
# ============================================================

# ─────────────────────────────────────────
#  PRODUCT DATABASE
# ─────────────────────────────────────────
products = [

    # ELECTRONICS
    {"id": 1,  "name": "Dell Inspiron 15 Laptop",   "brand": "Dell",      "category": "Electronics", "price": 2499, "rating": 4.3, "keywords": ["laptop", "dell", "electronics", "computer"]},
    {"id": 2,  "name": "Samsung Galaxy S24",          "brand": "Samsung",   "category": "Electronics", "price": 3299, "rating": 4.6, "keywords": ["phone", "samsung", "smartphone", "electronics"]},
    {"id": 3,  "name": "Apple iPad Pro",              "brand": "Apple",     "category": "Electronics", "price": 4199, "rating": 4.7, "keywords": ["ipad", "apple", "tablet", "electronics"]},
    {"id": 4,  "name": "Sony WH-1000XM5 Earbuds",    "brand": "Sony",      "category": "Electronics", "price": 899,  "rating": 4.8, "keywords": ["earbuds", "sony", "headphones", "electronics"]},
    {"id": 5,  "name": "Apple Watch Series 9",        "brand": "Apple",     "category": "Electronics", "price": 1799, "rating": 4.5, "keywords": ["watch", "apple", "smartwatch", "electronics"]},

    # SHOES
    {"id": 6,  "name": "Nike Air Max 270",            "brand": "Nike",      "category": "Shoes", "price": 459,  "rating": 4.5, "keywords": ["shoes", "nike", "sneakers", "running"]},
    {"id": 7,  "name": "Adidas Ultraboost 23",        "brand": "Adidas",    "category": "Shoes", "price": 529,  "rating": 4.4, "keywords": ["shoes", "adidas", "running", "sneakers"]},
    {"id": 8,  "name": "Vans Old Skool",              "brand": "Vans",      "category": "Shoes", "price": 299,  "rating": 4.3, "keywords": ["shoes", "vans", "sneakers", "casual"]},
    {"id": 9,  "name": "Dr. Martens 1460 Boots",     "brand": "Dr.Martens","category": "Shoes", "price": 699,  "rating": 4.6, "keywords": ["boots", "dr martens", "shoes"]},
    {"id": 10, "name": "Birkenstock Arizona Sandals", "brand": "Birkenstock","category": "Shoes","price": 349,  "rating": 4.2, "keywords": ["sandals", "birkenstock", "shoes"]},

    # CLOTHES
    {"id": 11, "name": "Uniqlo Ultra Light Down Jacket", "brand": "Uniqlo",   "category": "Clothes", "price": 299, "rating": 4.6, "keywords": ["jacket", "uniqlo", "clothes", "clothing"]},
    {"id": 12, "name": "Levi's 501 Original Jeans",      "brand": "Levis",    "category": "Clothes", "price": 349, "rating": 4.4, "keywords": ["jeans", "levis", "clothes", "clothing", "pants"]},
    {"id": 13, "name": "Nike Dri-FIT T-Shirt",           "brand": "Nike",     "category": "Clothes", "price": 129, "rating": 4.3, "keywords": ["tshirt", "t-shirt", "nike", "clothes", "clothing"]},
    {"id": 14, "name": "Champion Reverse Weave Hoodie",  "brand": "Champion", "category": "Clothes", "price": 249, "rating": 4.5, "keywords": ["hoodie", "champion", "clothes", "clothing"]},
    {"id": 15, "name": "Zara Slim Fit Dress",            "brand": "Zara",     "category": "Clothes", "price": 199, "rating": 4.1, "keywords": ["dress", "zara", "clothes", "clothing"]},

    # BOOKS
    {"id": 16, "name": "Atomic Habits - James Clear",      "brand": "Penguin",      "category": "Books", "price": 59, "rating": 4.9, "keywords": ["book", "books", "atomic habits", "self help"]},
    {"id": 17, "name": "The Alchemist - Paulo Coelho",     "brand": "HarperCollins","category": "Books", "price": 45, "rating": 4.8, "keywords": ["book", "books", "alchemist", "fiction", "novel"]},
    {"id": 18, "name": "Python Crash Course",              "brand": "No Starch",    "category": "Books", "price": 89, "rating": 4.7, "keywords": ["book", "books", "python", "programming", "coding"]},
    {"id": 19, "name": "Rich Dad Poor Dad - R. Kiyosaki", "brand": "Plata",        "category": "Books", "price": 55, "rating": 4.6, "keywords": ["book", "books", "rich dad", "finance", "self help"]},
    {"id": 20, "name": "The Psychology of Money",          "brand": "Harriman",     "category": "Books", "price": 65, "rating": 4.8, "keywords": ["book", "books", "psychology", "money", "finance"]},

    # BAGS
    {"id": 21, "name": "Samsonite Backpack 20L",       "brand": "Samsonite", "category": "Bags", "price": 349,  "rating": 4.5, "keywords": ["bag", "bags", "backpack", "samsonite"]},
    {"id": 22, "name": "Louis Vuitton Neverfull Tote", "brand": "LV",        "category": "Bags", "price": 5999, "rating": 4.9, "keywords": ["bag", "bags", "handbag", "tote", "lv", "louis vuitton"]},
    {"id": 23, "name": "Targus 15.6 Laptop Bag",       "brand": "Targus",    "category": "Bags", "price": 189,  "rating": 4.3, "keywords": ["bag", "bags", "laptop bag", "targus"]},
    {"id": 24, "name": "Nike Gym Duffel Bag",          "brand": "Nike",      "category": "Bags", "price": 229,  "rating": 4.4, "keywords": ["bag", "bags", "duffel", "gym bag", "nike"]},
    {"id": 25, "name": "Coach Leather Wallet",         "brand": "Coach",     "category": "Bags", "price": 499,  "rating": 4.6, "keywords": ["wallet", "coach", "bag", "bags"]},
]

# ─────────────────────────────────────────
#  SHIPPING OPTIONS/shipping tax rate
# ─────────────────────────────────────────
shipping_options = {
    "1": {"name": "Standard Delivery (5-7 days)", "cost": 0},
    "2": {"name": "Express Delivery (2-3 days)",  "cost": 15},
    "3": {"name": "Same-Day Delivery",            "cost": 30},
}

TAX_RATE = 0.08  # 8% SST


# ─────────────────────────────────────────
#  HELPER FUNCTIONS/keyword matching
# ─────────────────────────────────────────

def print_divider():
    print("=" * 52)

def print_line():
    print("-" * 52)

def search_products(keyword):
    """Search products by keyword matching name, brand, category, or keywords list."""
    keyword = keyword.lower().strip()
    results = []
    for product in products:
        if (keyword in product["name"].lower() or
            keyword in product["brand"].lower() or
            keyword in product["category"].lower() or
            any(keyword in kw for kw in product["keywords"])):
            results.append(product)
    return results

def display_search_results(results):
    """Display search results in a numbered list."""
    print()
    print_divider()
    print(f"  {'#':<4} {'PRODUCT':<30} {'PRICE':>8}  {'RATING'}")
    print_line()
    for i, p in enumerate(results, 1):
        print(f"  [{i}]  {p['name']:<30} RM {p['price']:>6}  {p['rating']} stars")
    print_divider()

def display_cart(cart):
    """Display current cart contents."""
    if not cart:
        print("\n  Your cart is empty.")
        return

    print()
    print_divider()
    print("       YOUR CART")
    print_line()
    print(f"  {'ITEM':<28} {'QTY':>4}  {'PRICE':>8}  {'SUBTOTAL':>10}")
    print_line()

    subtotal = 0
    for item in cart:
        item_total = item["price"] * item["qty"]
        subtotal += item_total
        print(f"  {item['name']:<28} x{item['qty']:>3}  RM {item['price']:>6}  RM {item_total:>8}")

    print_line()
    print(f"  {'SUBTOTAL':<42} RM {subtotal:>8.2f}")
    print_divider()

def checkout(cart, customer_name):
    """Handle shipping selection and print final receipt."""
    if not cart:
        print("\n  Your cart is empty. Add items before checking out.")
        return

    subtotal = sum(item["price"] * item["qty"] for item in cart)

    # Shipping selection/tax calculation
    print()
    print_divider()
    print("  SELECT SHIPPING METHOD")
    print_line()
    for key, option in shipping_options.items():
        cost = f"RM {option['cost']}" if option["cost"] > 0 else "FREE"
        print(f"  [{key}]  {option['name']:<35} {cost}")
    print_divider()

    while True:
        shipping_choice = input("\n  Enter shipping option (1/2/3): ").strip()
        if shipping_choice in shipping_options:
            selected_shipping = shipping_options[shipping_choice]
            break
        else:
            print("  Invalid choice. Please enter 1, 2, or 3.")

    shipping_cost = selected_shipping["cost"]
    tax_amount    = subtotal * TAX_RATE
    total         = subtotal + shipping_cost + tax_amount

    # Print receipt
    print()
    print_divider()
    print("       AMAZON ORDER SUMMARY")
    print(f"       Customer: {customer_name}")
    print_line()
    print(f"  {'ITEM':<28} {'QTY':>4}  {'SUBTOTAL':>10}")
    print_line()
    for item in cart:
        item_total = item["price"] * item["qty"]
        print(f"  {item['name']:<28} x{item['qty']:>3}  RM {item_total:>8.2f}")
    print_line()
    print(f"  {'Subtotal':<42} RM {subtotal:>8.2f}")
    print(f"  {'Shipping (' + selected_shipping['name'] + ')':<42} RM {shipping_cost:>8.2f}")
    print(f"  {'Tax (8% SST)':<42} RM {tax_amount:>8.2f}")
    print_line()
    print(f"  {'TOTAL':<42} RM {total:>8.2f}")
    print_divider()
    print(f"\n  Thank you for shopping, {customer_name}!")
    print("  Your order has been placed successfully.")
    print_divider()

#Main code & testing 


def main():
    cart = []

    # Welcome screen
    print()
    print_divider()
    print("       WELCOME TO AMAZON SIMULATOR")
    print("       Your one-stop online shopping experience")
    print_divider()

    customer_name = input("\n  Enter your name: ").strip()
    if not customer_name:
        customer_name = "Customer"

    print(f"\n  Hello, {customer_name}! Let's start shopping.\n")

    # Main shopping loop
    while True:
        print_divider()
        print("  MAIN MENU")
        print_line()
        print("  [1]  Search for a product")
        print("  [2]  View cart")
        print("  [3]  Checkout")
        print("  [4]  Exit")
        print_divider()

        menu_choice = input("\n  Enter your choice (1/2/3/4): ").strip()

        # ── SEARCH ──
        if menu_choice == "1":
            keyword = input("\n  Search: ").strip()
            if not keyword:
                print("  Please enter a search term.")
                continue

            results = search_products(keyword)

            if not results:
                print(f"\n  No results found for '{keyword}'.")
                print("  Try: laptop, phone, shoes, jacket, book, bag, etc.")
                continue

            print(f"\n  Found {len(results)} result(s) for '{keyword}':")
            display_search_results(results)

            # Product selection
            while True:
                pick = input("\n  Enter product number to add to cart (or 0 to go back): ").strip()
                if pick == "0":
                    break
                if not pick.isdigit() or int(pick) < 1 or int(pick) > len(results):
                    print(f"  Please enter a number between 1 and {len(results)}.")
                    continue

                selected_product = results[int(pick) - 1]

                # Quantity input
                while True:
                    qty_input = input(f"\n  How many '{selected_product['name']}' do you want? ").strip()
                    if qty_input.isdigit() and int(qty_input) > 0:
                        qty = int(qty_input)
                        break
                    else:
                        print("  Please enter a valid quantity (1 or more).")

                # Check if product already in cart
                existing = next((i for i in cart if i["id"] == selected_product["id"]), None)
                if existing:
                    existing["qty"] += qty
                    print(f"\n  Updated '{selected_product['name']}' quantity to {existing['qty']} in your cart.")
                else:
                    cart.append({
                        "id":    selected_product["id"],
                        "name":  selected_product["name"],
                        "price": selected_product["price"],
                        "qty":   qty,
                    })
                    item_subtotal = selected_product["price"] * qty
                    print(f"\n  Added to cart: {selected_product['name']}")
                    print(f"  Quantity: {qty}  |  Subtotal: RM {item_subtotal:.2f}")

                next_action = input("\n  [1] Search again   [2] View cart   [3] Back to menu\n  Choice: ").strip()
                if next_action == "2":
                    display_cart(cart)
                    break
                else:
                    break

        
        elif menu_choice == "2":
            display_cart(cart)

        
        elif menu_choice == "3":
            checkout(cart, customer_name)
            cart.clear()
            print("\nWould you like to shop again?")

        
        elif menu_choice == "4":
            print(f"\n  Thanks for visiting, {customer_name}. See you next time!")
            print_divider()
            break

        else:
            print("  Invalid choice. Please enter 1, 2, 3, or 4.")


# ─────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────
if __name__ == "__main__":
    main()