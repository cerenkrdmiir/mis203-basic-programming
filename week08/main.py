from cafe import Order
from storage import (
    MENU_FILE,
    append_order,
    load_menu,
    load_orders,
    save_menu,
    write_report,
)


def print_menu(menu):
    for item in menu.values():
        print(item)


def handle_order(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    order_id = len(load_orders()) + 1
    order = Order(order_id, customer)

    while True:
        raw_code = input("Item code (or done): ").strip()
        if raw_code.lower() == "done":
            break

        code = raw_code.upper()
        if code not in menu:
            print("Unknown code.")
            continue

        raw_qty = input("Quantity: ").strip()
        try:
            qty = int(raw_qty)
            if str(qty) != raw_qty and not raw_qty.startswith("+"):
                # float girilirse (ör. 2.5) int() hata verir, zaten except'e düşer;
                # "3abc" gibi girdiler de except'e düşer.
                pass
        except ValueError:
            print("Enter a whole number.")
            continue

        if qty < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if not item.can_sell(qty):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        if order.add(item, qty):
            print(f"Added: {qty} x {item.name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def handle_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        total_items = sum(items.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def handle_report(menu):
    orders = load_orders()
    num_orders = len(orders)
    revenue = round(sum(order[3] for order in orders), 2)
    avg_order = round(revenue / num_orders, 2) if num_orders > 0 else 0.0

    item_counts = {}
    for _, _, items, _ in orders:
        for code, qty in items.items():
            item_counts[code] = item_counts.get(code, 0) + qty

    best_seller_text = "none"
    if item_counts:
        best_code = max(item_counts, key=lambda c: item_counts[c])
        best_qty = item_counts[best_code]
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller_text = f"{best_name} ({best_qty})"

    category_counts = {}
    for code, qty in item_counts.items():
        if code in menu:
            cat = menu[code].category
            category_counts[cat] = category_counts.get(cat, 0) + qty

    low_stock_items = [
        f"{item.name} ({item.stock})"
        for item in menu.values()
        if item.stock < 5
    ]
    low_stock_text = ", ".join(low_stock_items) if low_stock_items else "none"

    lines = [
        f"Orders: {num_orders}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {avg_order:.2f} TRY",
        f"Best seller: {best_seller_text}",
        "Items sold by category:",
    ]
    for cat, qty in category_counts.items():
        lines.append(f"  {cat}: {qty}")
    lines.append(f"Low stock: {low_stock_text}")

    for line in lines:
        print(line)

    write_report(lines)
    print("Report saved to data/report.txt.")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return

    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("menu / order / history / report / quit: ").strip().lower()
        if command == "menu":
            print_menu(menu)
        elif command == "order":
            handle_order(menu)
        elif command == "history":
            handle_history()
        elif command == "report":
            handle_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
