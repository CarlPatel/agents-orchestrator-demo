# Storefront requirements

Prices are nonnegative integer US cents. Each line has a positive integer quantity. Reject invalid amounts and quantities with `ValueError`.

A cart subtotal is the sum of each unit price multiplied by its quantity. An empty cart has a subtotal of zero. Checkout requires at least one line.

Charge $5 shipping per order for subtotals below $100. Orders with a subtotal of $100 or more ship free. The checkout total is the subtotal plus shipping.
