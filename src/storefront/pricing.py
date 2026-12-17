from .cart import LineItem, subtotal
from .shipping import shipping_cost


def checkout_total(items: list[LineItem]) -> int:
    if not items:
        raise ValueError("checkout requires at least one item")
    amount = subtotal(items)
    return amount + shipping_cost(amount)
