import unittest

from storefront.shipping import shipping_cost


class ShippingTests(unittest.TestCase):
    def test_standard_shipping(self):
        self.assertEqual(shipping_cost(9_999), 500)

    def test_free_shipping(self):
        self.assertEqual(shipping_cost(10_001), 0)

    def test_invalid_subtotal(self):
        for amount in (-1, 1.5, True):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                shipping_cost(amount)
