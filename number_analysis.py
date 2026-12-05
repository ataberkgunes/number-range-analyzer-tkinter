"""Pure number-range operations used by the desktop interface."""

from math import isqrt

MAX_RANGE_SIZE = 10_000
MAX_ABSOLUTE_VALUE = 1_000_000_000


def validate_range(start, end):
    if type(start) is not int or type(end) is not int:
        raise ValueError("Enter whole numbers.")
    if start > end:
        raise ValueError("The start must not exceed the end.")
    if max(abs(start), abs(end)) > MAX_ABSOLUTE_VALUE:
        raise ValueError("Values must be between -1,000,000,000 and 1,000,000,000.")
    if end - start + 1 > MAX_RANGE_SIZE:
        raise ValueError(f"Select a range containing at most {MAX_RANGE_SIZE:,} numbers.")


def list_numbers(start, end):
    validate_range(start, end)
    return list(range(start, end + 1))


def find_divisible_numbers(start, end, divisor):
    validate_range(start, end)
    if type(divisor) is not int or divisor <= 0:
        raise ValueError("The divisor must be a positive integer.")
    first = start + (-start % divisor)
    return list(range(first, end + 1, divisor))


def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    return all(number % factor != 0 for factor in range(3, isqrt(number) + 1, 2))


def find_primes(start, end):
    validate_range(start, end)
    return [number for number in range(max(2, start), end + 1) if is_prime(number)]
