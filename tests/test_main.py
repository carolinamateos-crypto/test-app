import unittest

from main import calculate_tip


class CalculateTipTests(unittest.TestCase):
    def test_calculates_tip(self):
        self.assertEqual(calculate_tip(80, 15), 12)

    def test_zero_percent_tip(self):
        self.assertEqual(calculate_tip(50, 0), 0)

    def test_rejects_negative_bill(self):
        with self.assertRaises(ValueError):
            calculate_tip(-1, 10)

    def test_rejects_negative_tip_percentage(self):
        with self.assertRaises(ValueError):
            calculate_tip(20, -5)


if __name__ == "__main__":
    unittest.main()
