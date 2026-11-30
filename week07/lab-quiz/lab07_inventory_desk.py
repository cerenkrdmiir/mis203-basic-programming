inventory = {
    "M101": {"name": "Lipstick", "price": 25.0, "stock": 12},
    "M102": {"name": "Mascara", "price": 30.0, "stock": 6},
    "M103": {"name": "Blush", "price": 28.0, "stock": 8},
}


def show_stock():
    for code, item in inventory.items():
        print(f"{code} | {item['name']} | ${item['price']} | Stock: {item['stock']}")


def sell_item():
    code = input("Product code: ").strip().upper()
    qty = int(input("Quantity: "))
    if code in inventory and inventory[code]["stock"] >= qty:
        inventory[code]["stock"] -= qty
        print("Sold.")
    else:
        print("Invalid code or not enough stock.")


def restock_item():
    code = input("Product code: ").strip().upper()
    qty = int(input("Quantity: "))
    if code in inventory:
        inventory[code]["stock"] += qty
        print("Restocked.")
    else:
        print("Invalid code.")


def print_report():
    total_qty = sum(item["stock"] for item in inventory.values())
    total_val = sum(item["stock"] * item["price"] for item in inventory.values())
    print(f"Total items: {total_qty} | Total value: ${total_val:.2f}")


while True:
    cmd = input("\nCommand (stock / sell / restock / report / exit): ").strip().lower()
    if cmd == "stock":
        show_stock()
    elif cmd == "sell":
        sell_item()
    elif cmd == "restock":
        restock_item()
    elif cmd == "report":
        print_report()
    elif cmd == "exit":
        break
    else:
        print("Unknown command.")
