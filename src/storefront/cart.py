from dataclasses import dataclass


def validate_cents(amount: int) -> None:
    if type(amount) is not int or amount < 0:
        raise ValueError("expected nonnegative integer cents")


@dataclass(frozen=True)
class LineItem:
    unit_price_cents: int
    quantity: int = 1

    def __post_init__(self) -> None:
        validate_cents(self.unit_price_cents)
        if type(self.quantity) is not int or self.quantity < 1:
            raise ValueError("expected a positive integer quantity")


def subtotal(items: list[LineItem]) -> int:
    return sum(item.unit_price_cents * item.quantity for item in items)
