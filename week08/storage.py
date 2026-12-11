from pathlib import Path
from cafe import CATEGORIES, MenuItem

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    if not MENU_FILE.exists():
        return menu

    lines = MENU_FILE.read_text(encoding="utf-8").splitlines()
    for idx, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split("|")
        if len(parts) != 5:
            print(f"Skipped line {idx}: {raw_line}")
            continue

        code, name, category, price_str, stock_str = [p.strip() for p in parts]
        category_lower = category.lower()

        if category_lower not in CATEGORIES:
            print(f"Skipped line {idx}: {raw_line}")
            continue

        try:
            price = float(price_str)
            stock = int(stock_str)
        except ValueError:
            print(f"Skipped line {idx}: {raw_line}")
            continue

        if price < 0 or stock < 0:
            print(f"Skipped line {idx}: {raw_line}")
            continue

        upper_code = code.upper()
        menu[upper_code] = MenuItem(upper_code, name, category_lower, price, stock)

    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    content = "\n".join(item.to_line() for item in menu.values())
    if content:
        content += "\n"
    MENU_FILE.write_text(content, encoding="utf-8")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    with ORDERS_FILE.open("a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    orders = []
    if not ORDERS_FILE.exists():
        return orders

    lines = ORDERS_FILE.read_text(encoding="utf-8").splitlines()
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split("|")
        if len(parts) != 4:
            continue

        order_id_str, customer, items_part, total_str = parts
        try:
            order_id = int(order_id_str)
            total = float(total_str)
        except ValueError:
            continue

        items = {}
        if items_part.strip():
            for pair in items_part.split(","):
                if ":" not in pair:
                    continue
                code, qty_str = pair.split(":", 1)
                try:
                    items[code.strip().upper()] = int(qty_str.strip())
                except ValueError:
                    continue

        orders.append((order_id, customer, items, total))

    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    text = "\n".join(lines)
    if text:
        text += "\n"
    REPORT_FILE.write_text(text, encoding="utf-8")
