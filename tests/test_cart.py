import unittest

from storefront.cart import LineItem, subtotal


class CartTests(unittest.TestCase):
    def test_empty_cart(self):
        self.assertEqual(subtotal([]), 0)

    def test_quantities_and_default_quantity(self):
        self.assertEqual(subtotal([LineItem(250, 3), LineItem(99), LineItem(0)]), 849)

    def test_invalid_prices(self):
        for price in (-1, 1.5, True):
            with self.subTest(price=price), self.assertRaises(ValueError):
                LineItem(price)

    def test_invalid_quantities(self):
        for quantity in (0, -1, 1.5, True):
            with self.subTest(quantity=quantity), self.assertRaises(ValueError):
                LineItem(250, quantity)
