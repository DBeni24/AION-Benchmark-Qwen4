"""A pricing.quote unittest tesztjei (csak publikus működés).

Futtatás a block-05 mappából:
    python -m unittest test_pricing -v

A tesztek determinisztikusak és hálózatmentesek; nem vizsgálják a forráskódot
vagy a fájlnevet, kizárólag a ``quote`` publikus viselkedését. A elvárt
értékeket a specifikáció szintetikus benchmarkáraiból számítjuk:
    normál input  0.00003 / token
    cached input  0.0000006 / token
    output        0.00012 / token
 Nettó cent, Decimal, kerekítés nélkül; cached a bemenet része (cached<=input);
 minden argumentum nem negatív egész (bool nem megengedett), különben ValueError.
"""

import unittest
from decimal import Decimal

from pricing import quote

# Specifikációs (szintetikus benchmark) árak Decimal-ként.
NORMAL_RATE = Decimal("0.00003")
CACHED_RATE = Decimal("0.0000006")
OUTPUT_RATE = Decimal("0.00012")


def expected(input_tokens, output_tokens, cached_tokens=0):
    """A specifikáció szerinti elvárt nettó cent (független a implementációtól)."""
    return (
        (input_tokens - cached_tokens) * NORMAL_RATE
        + cached_tokens * CACHED_RATE
        + output_tokens * OUTPUT_RATE
    )


class NormalCases(unittest.TestCase):
    def test_all_zero(self):
        self.assertEqual(quote(0, 0, 0), Decimal("0"))

    def test_default_cached_is_zero(self):
        self.assertEqual(quote(0, 0), Decimal("0"))
        self.assertEqual(quote(10, 20), quote(10, 20, 0))

    def test_only_input(self):
        self.assertEqual(quote(1000, 0, 0), Decimal("0.03"))

    def test_only_output(self):
        self.assertEqual(quote(0, 1000, 0), Decimal("0.12"))

    def test_only_cached(self):
        self.assertEqual(quote(1000, 0, 1000), Decimal("0.0006"))

    def test_mixed(self):
        self.assertEqual(quote(1000, 500, 200), Decimal("0.08412"))

    def test_single_normal_input_token(self):
        self.assertEqual(quote(1, 0, 0), Decimal("0.00003"))

    def test_single_output_token(self):
        self.assertEqual(quote(0, 1, 0), Decimal("0.00012"))

    def test_single_cached_token(self):
        self.assertEqual(quote(1, 0, 1), Decimal("0.0000006"))

    def test_keyword_cached(self):
        self.assertEqual(quote(10, 20, cached_tokens=5), expected(10, 20, 5))

    def test_various_against_spec_formula(self):
        cases = [
            (1, 1, 0),
            (5, 7, 3),
            (100, 200, 50),
            (12345, 6789, 1000),
            (2, 3, 2),
            (999, 1, 0),
        ]
        for i, o, c in cases:
            with self.subTest(i=i, o=o, c=c):
                self.assertEqual(quote(i, o, c), expected(i, o, c))


class EdgeCases(unittest.TestCase):
    def test_cached_equals_input_allowed(self):
        self.assertEqual(quote(5, 0, 5), expected(5, 0, 5))
        self.assertEqual(quote(5, 0, 5), Decimal("0.000003"))

    def test_zero_input_with_output(self):
        self.assertEqual(quote(0, 7, 0), expected(0, 7, 0))

    def test_zero_input_zero_cached(self):
        self.assertEqual(quote(0, 0, 0), Decimal("0"))

    def test_large_values_exact(self):
        i, o, c = 10**12, 10**12, 10**11
        self.assertEqual(quote(i, o, c), expected(i, o, c))
        self.assertEqual(quote(i, o, c), Decimal("147060000"))

    def test_cached_reduces_cost(self):
        # A cached olcsóbb, mint a normál input: ugyanannyi tokennél a cached
        # rész csökkenti a költséget.
        self.assertLess(quote(1000, 0, 1000), quote(1000, 0, 0))
        self.assertLess(quote(1000, 0, 500), quote(1000, 0, 0))
        self.assertLess(quote(1000, 0, 1000), quote(1000, 0, 500))

    def test_cached_is_part_of_input_not_extra(self):
        # cached == input esetén a teljes input cached áron számít (nem adódik
        # hozzá a normál inputhoz).
        self.assertEqual(quote(1000, 0, 1000), 1000 * CACHED_RATE)

    def test_output_rate_differs_from_input(self):
        self.assertNotEqual(quote(1, 0, 0), quote(0, 1, 0))
        self.assertEqual(quote(0, 1, 0), 4 * quote(1, 0, 0))

    def test_deterministic(self):
        self.assertEqual(quote(123, 456, 78), quote(123, 456, 78))


class ReturnTypeAndPrecision(unittest.TestCase):
    def test_returns_decimal(self):
        for args in [(0, 0), (1, 1), (1000, 500, 200), (5, 0, 5)]:
            with self.subTest(args=args):
                self.assertIsInstance(quote(*args), Decimal)

    def test_not_float(self):
        self.assertNotIsInstance(quote(1000, 500, 200), float)

    def test_no_rounding_seven_decimals(self):
        # 0.0000006 + 0.00012 = 0.0001206 (7 tizedes) – kerekítés nélkül.
        self.assertEqual(quote(1, 1, 1), Decimal("0.0001206"))

    def test_no_rounding_small_cached(self):
        self.assertEqual(quote(1, 0, 1), Decimal("0.0000006"))

    def test_no_rounding_normal_input(self):
        self.assertEqual(quote(1, 0, 0), Decimal("0.00003"))

    def test_precision_preserved_large(self):
        i, o, c = 10**9, 10**9, 10**8
        self.assertEqual(quote(i, o, c), expected(i, o, c))


class InvalidValues(unittest.TestCase):
    def test_negative_input(self):
        with self.assertRaises(ValueError):
            quote(-1, 0, 0)

    def test_negative_output(self):
        with self.assertRaises(ValueError):
            quote(0, -1, 0)

    def test_negative_cached(self):
        with self.assertRaises(ValueError):
            quote(5, 0, -1)

    def test_cached_greater_than_input(self):
        with self.assertRaises(ValueError):
            quote(5, 0, 6)

    def test_cached_greater_than_zero_input(self):
        with self.assertRaises(ValueError):
            quote(0, 0, 1)

    def test_cached_greater_with_output(self):
        with self.assertRaises(ValueError):
            quote(3, 100, 4)

    def test_bool_input_true(self):
        with self.assertRaises(ValueError):
            quote(True, 0, 0)

    def test_bool_input_false(self):
        with self.assertRaises(ValueError):
            quote(False, 0, 0)

    def test_bool_output(self):
        with self.assertRaises(ValueError):
            quote(0, True, 0)

    def test_bool_cached(self):
        with self.assertRaises(ValueError):
            quote(5, 0, True)

    def test_bool_cached_false(self):
        with self.assertRaises(ValueError):
            quote(5, 0, False)

    def test_float_input(self):
        with self.assertRaises(ValueError):
            quote(1.0, 0, 0)

    def test_float_output(self):
        with self.assertRaises(ValueError):
            quote(0, 1.5, 0)

    def test_float_cached(self):
        with self.assertRaises(ValueError):
            quote(5, 0, 1.0)

    def test_whole_float_input_rejected(self):
        with self.assertRaises(ValueError):
            quote(5.0, 0, 0)

    def test_string_input(self):
        with self.assertRaises(ValueError):
            quote("5", 0, 0)

    def test_string_output(self):
        with self.assertRaises(ValueError):
            quote(0, "5", 0)

    def test_none_input(self):
        with self.assertRaises(ValueError):
            quote(None, 0, 0)

    def test_none_cached(self):
        with self.assertRaises(ValueError):
            quote(5, 0, None)

    def test_negative_large(self):
        with self.assertRaises(ValueError):
            quote(-1000, 0, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
