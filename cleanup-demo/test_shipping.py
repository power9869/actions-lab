import unittest

from shipping import calculate_shipping


class ShippingTests(unittest.TestCase):
    def test_below_free_threshold(self):
        self.assertEqual(calculate_shipping(49_999), 3_000)

    def test_free_at_threshold(self):
        self.assertEqual(calculate_shipping(50_000), 0)

    def test_remote_below_threshold(self):
        self.assertEqual(calculate_shipping(49_999, remote_area=True), 6_000)

    def test_remote_fee_applies_even_when_free(self):
        self.assertEqual(calculate_shipping(50_000, remote_area=True), 3_000)


if __name__ == '__main__':
    unittest.main()
