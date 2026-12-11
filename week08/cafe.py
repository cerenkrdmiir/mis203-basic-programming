CATEGORIES = ("coffee", "tea", "food")
class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code.upper()
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)

    def can_sell(self, quantity):
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock -= quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return (
            f"{self.code:<4} {self.name:<15} {self.category:<8} "
            f"{self.price:>6.2f} TRY  stock: {self.stock}"
        )


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []  # [(code, name, quantity, line_total), ...]

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False
        line_total = round(item.price * quantity, 2)
        self.lines.append((item.code, item.name, quantity, line_total))
        return True

    def subtotal(self):
        return round(sum(line[3] for line in self.lines), 2)

    def discount(self):
        sub = self.subtotal()
        if sub >= 300:
            return round(sub * 0.10, 2)
        return 0.0

    def total(self):
        return round(self.subtotal() - self.discount(), 2)

    def to_line(self):
        items_str = ",".join(f"{code}:{qty}" for code, _, qty, _ in self.lines)
        return f"{self.order_id}|{self.customer}|{items_str}|{self.total():.2f}"

    def receipt(self):
        lines_out = [f"--- Order {self.order_id}: {self.customer} ---"]
        for _, name, qty, line_total in self.lines:
            lines_out.append(f"{qty} x {name:<15} {line_total:>7.2f} TRY")
        lines_out.append(f"Subtotal: {self.subtotal():.2f} TRY")
        lines_out.append(f"Discount: {self.discount():.2f} TRY")
        lines_out.append(f"Total: {self.total():.2f} TRY")
        return "\n".join(lines_out)
