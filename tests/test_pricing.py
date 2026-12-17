import unittest

from storefront.cart import LineItem
from storefront.pricing import checkout_total


class PricingTests(unittest.TestCase):
    def test_empty_checkout(self):
        with self.assertRaises(ValueError):
            checkout_total([])

    def test_shipping_charged_once_per_order(self):
        self.assertEqual(checkout_total([LineItem(500, 2), LineItem(125)]), 1_625)

    def test_free_shipping_based_on_combined_subtotal(self):
        self.assertEqual(checkout_total([LineItem(6_000), LineItem(5_000)]), 11_000)
