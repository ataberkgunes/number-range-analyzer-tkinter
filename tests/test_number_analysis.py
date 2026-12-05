import unittest

from number_analysis import (
    find_divisible_numbers,
    find_primes,
    is_prime,
    list_numbers,
    validate_range,
)


class NumberAnalysisTests(unittest.TestCase):
    def test_inclusive_range(self):
        self.assertEqual(list_numbers(2, 5), [2, 3, 4, 5])

    def test_single_value(self):
        self.assertEqual(list_numbers(4, 4), [4])

    def test_negative_range(self):
        self.assertEqual(list_numbers(-2, 1), [-2, -1, 0, 1])

    def test_divisors(self):
        for divisor in (2, 3, 4, 5, 9):
            with self.subTest(divisor=divisor):
                expected = [n for n in range(-10, 21) if n % divisor == 0]
                self.assertEqual(find_divisible_numbers(-10, 20, divisor), expected)

    def test_divisibility_no_matches(self):
        self.assertEqual(find_divisible_numbers(1, 2, 9), [])

    def test_invalid_divisor(self):
        for divisor in (0, -2):
            with self.assertRaises(ValueError):
                find_divisible_numbers(1, 10, divisor)

    def test_primes(self):
        self.assertEqual(find_primes(-5, 20), [2, 3, 5, 7, 11, 13, 17, 19])

    def test_prime_boundaries(self):
        for number in (-5, 0, 1, 4, 9, 25, 49, 121):
            self.assertFalse(is_prime(number))
        for number in (2, 3, 97, 9973):
            self.assertTrue(is_prime(number))

    def test_reversed_range(self):
        with self.assertRaises(ValueError):
            list_numbers(5, 2)

    def test_range_limit(self):
        validate_range(1, 10_000)
        with self.assertRaises(ValueError):
            list_numbers(1, 10_001)

    def test_absolute_value_limit(self):
        with self.assertRaises(ValueError):
            validate_range(1_000_000_001, 1_000_000_001)

    def test_non_integer(self):
        for value in ("3", 3.5, True):
            with self.assertRaises(ValueError):
                validate_range(value, 10)


if __name__ == "__main__":
    unittest.main()
