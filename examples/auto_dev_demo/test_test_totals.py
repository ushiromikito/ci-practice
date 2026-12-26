import unittest

from test_totals import total_test_results


class ExampleTests(unittest.TestCase):
    def test_combines_all_outcomes(self):
        self.assertEqual(total_test_results(4, 2, 1), 7)

    def test_accepts_zero(self):
        self.assertEqual(total_test_results(0, 0, 0), 0)

    def test_rejects_a_negative_count_in_each_position(self):
        for counts in ((-1, 2, 3), (1, -2, 3), (1, 2, -3)):
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                total_test_results(*counts)

    def test_rejects_non_integer_counts(self):
        for count in (True, 1.5, "1"):
            with self.subTest(count=count), self.assertRaises(TypeError):
                total_test_results(count, 0, 0)
