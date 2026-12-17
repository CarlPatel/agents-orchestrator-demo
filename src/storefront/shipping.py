from .cart import validate_cents


def shipping_cost(subtotal_cents: int) -> int:
    validate_cents(subtotal_cents)
    if subtotal_cents >= 10_000:
        return 0
    return 500
