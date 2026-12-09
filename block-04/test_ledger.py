"""A ledger csomag (summarize + to_csv) unittest tesztjei.

Futtatás a block-04 mappából:
    python -m unittest test_ledger -v
"""

import unittest
from decimal import Decimal

from ledger import summarize, to_csv


def row(rid, ts, provider, net, status="success"):
    return {
        "id": rid,
        "timestamp": ts,
        "provider": provider,
        "net_huf": net,
        "status": status,
    }


class SummarizeBasic(unittest.TestCase):
    def test_empty_list_gives_empty_dict(self):
        self.assertEqual(summarize([], "2026-01"), {})

    def test_single_row_default_vat(self):
        rows = [row(1, "2026-01-15", "openai", "100")]
        self.assertEqual(summarize(rows, "2026-01"), {"openai": Decimal("127.00")})

    def test_vat_zero_gross_equals_net(self):
        rows = [row(1, "2026-01-15", "openai", "100.55")]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("100.55")})

    def test_custom_vat(self):
        rows = [row(1, "2026-01-15", "openai", "100")]
        self.assertEqual(summarize(rows, "2026-01", vat=0.1), {"openai": Decimal("110.00")})

    def test_multiple_providers(self):
        rows = [
            row(1, "2026-01-05", "openai", "100"),
            row(2, "2026-01-06", "anthropic", "200"),
        ]
        self.assertEqual(
            summarize(rows, "2026-01", vat=0),
            {"openai": Decimal("100.00"), "anthropic": Decimal("200.00")},
        )

    def test_same_provider_sums(self):
        rows = [
            row(1, "2026-01-05", "openai", "10.25"),
            row(2, "2026-01-06", "openai", "20.50"),
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("30.75")})

    def test_numeric_types_accepted(self):
        rows = [
            row(1, "2026-01-05", "a", 10),          # int
            row(2, "2026-01-05", "b", 10.5),        # float
            row(3, "2026-01-05", "c", "10.25"),     # str
            row(4, "2026-01-05", "d", Decimal("10.10")),  # Decimal
        ]
        self.assertEqual(
            summarize(rows, "2026-01", vat=0),
            {
                "a": Decimal("10.00"),
                "b": Decimal("10.50"),
                "c": Decimal("10.25"),
                "d": Decimal("10.10"),
            },
        )


class SummarizeFiltering(unittest.TestCase):
    def test_only_target_month_counts(self):
        rows = [
            row(1, "2026-01-15", "openai", "100"),
            row(2, "2026-02-15", "openai", "999"),
            row(3, "2025-12-31", "openai", "999"),
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("100.00")})

    def test_failed_status_counts(self):
        rows = [
            row(1, "2026-01-15", "openai", "100", status="success"),
            row(2, "2026-01-16", "openai", "50", status="failed"),
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("150.00")})

    def test_cancelled_excluded(self):
        rows = [
            row(1, "2026-01-15", "openai", "100", status="success"),
            row(2, "2026-01-16", "openai", "999", status="cancelled"),
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("100.00")})

    def test_all_cancelled_gives_empty(self):
        rows = [row(1, "2026-01-15", "openai", "100", status="cancelled")]
        self.assertEqual(summarize(rows, "2026-01"), {})

    def test_other_status_excluded(self):
        rows = [
            row(1, "2026-01-15", "openai", "100", status="success"),
            row(2, "2026-01-16", "openai", "999", status="pending"),
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("100.00")})

    def test_duplicate_id_first_occurrence_wins(self):
        rows = [
            row(1, "2026-01-15", "openai", "100"),
            row(1, "2026-01-16", "openai", "999"),  # same id -> ignored
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("100.00")})

    def test_duplicate_id_first_is_cancelled(self):
        # Global dedup: the first occurrence (cancelled) is canonical, so the
        # later success with the same id is ignored entirely.
        rows = [
            row(1, "2026-01-15", "openai", "100", status="cancelled"),
            row(1, "2026-01-16", "openai", "50", status="success"),
        ]
        self.assertEqual(summarize(rows, "2026-01"), {})

    def test_duplicate_id_first_in_other_month(self):
        rows = [
            row(1, "2026-02-15", "openai", "100"),  # first occurrence, other month
            row(1, "2026-01-16", "openai", "50"),    # same id -> ignored
        ]
        self.assertEqual(summarize(rows, "2026-01"), {})


class SummarizeRounding(unittest.TestCase):
    def test_round_half_up(self):
        # 1.005 -> 1.01 with ROUND_HALF_UP (ROUND_HALF_EVEN would give 1.00).
        rows = [row(1, "2026-01-15", "openai", "1.005")]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("1.01")})

    def test_round_down_below_half(self):
        rows = [row(1, "2026-01-15", "openai", "1.004")]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("1.00")})

    def test_rounding_applied_to_final_sum_not_per_row(self):
        # 0.005 + 0.005 = 0.010 -> 0.01. Per-row rounding would give 0.02.
        rows = [
            row(1, "2026-01-15", "openai", "0.005"),
            row(2, "2026-01-16", "openai", "0.005"),
        ]
        self.assertEqual(summarize(rows, "2026-01", vat=0), {"openai": Decimal("0.01")})

    def test_gross_rounding_with_vat(self):
        # net 10.00 * 1.27 = 12.70 exactly.
        rows = [row(1, "2026-01-15", "openai", "10.00")]
        self.assertEqual(summarize(rows, "2026-01"), {"openai": Decimal("12.70")})

    def test_values_are_two_decimal_decimals(self):
        rows = [row(1, "2026-01-15", "openai", "1")]
        value = summarize(rows, "2026-01", vat=0)["openai"]
        self.assertIsInstance(value, Decimal)
        self.assertEqual(value.as_tuple().exponent, -2)


class SummarizeErrors(unittest.TestCase):
    def test_negative_net_raises(self):
        rows = [row(1, "2026-01-15", "openai", "-5")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01")

    def test_non_numeric_net_raises(self):
        rows = [row(1, "2026-01-15", "openai", "abc")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01")

    def test_invalid_date_raises(self):
        rows = [row(1, "2026-02-30", "openai", "5")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01")

    def test_malformed_date_raises(self):
        rows = [row(1, "not-a-date", "openai", "5")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01")

    def test_non_padded_date_raises(self):
        rows = [row(1, "2026-1-5", "openai", "5")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01")

    def test_missing_key_raises(self):
        r = row(1, "2026-01-15", "openai", "5")
        del r["net_huf"]
        with self.assertRaises(ValueError):
            summarize([r], "2026-01")

    def test_missing_id_raises(self):
        r = row(1, "2026-01-15", "openai", "5")
        del r["id"]
        with self.assertRaises(ValueError):
            summarize([r], "2026-01")

    def test_negative_vat_raises(self):
        rows = [row(1, "2026-01-15", "openai", "5")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01", vat=-0.1)

    def test_invalid_month_raises(self):
        rows = [row(1, "2026-01-15", "openai", "5")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-13")

    def test_nan_net_raises(self):
        rows = [row(1, "2026-01-15", "openai", "NaN")]
        with self.assertRaises(ValueError):
            summarize(rows, "2026-01")


class ToCsv(unittest.TestCase):
    def test_header_and_sorted_rows(self):
        summary = {"zeta": Decimal("2.00"), "alpha": Decimal("1.50")}
        self.assertEqual(to_csv(summary), "provider,gross_huf\nalpha,1.50\nzeta,2.00\n")

    def test_two_decimals(self):
        summary = {"a": Decimal("1")}
        self.assertEqual(to_csv(summary), "provider,gross_huf\na,1.00\n")

    def test_lf_line_endings(self):
        csv_text = to_csv({"a": Decimal("1.00")})
        self.assertNotIn("\r", csv_text)
        self.assertTrue(csv_text.endswith("\n"))

    def test_empty_summary_header_only(self):
        self.assertEqual(to_csv({}), "provider,gross_huf\n")

    def test_standard_quoting_comma(self):
        summary = {"a,b": Decimal("1.00")}
        self.assertEqual(to_csv(summary), 'provider,gross_huf\n"a,b",1.00\n')

    def test_standard_quoting_quote(self):
        summary = {'a"b': Decimal("1.00")}
        self.assertEqual(to_csv(summary), 'provider,gross_huf\n"a""b",1.00\n')

    def test_standard_quoting_newline(self):
        summary = {"a\nb": Decimal("1.00")}
        self.assertEqual(to_csv(summary), 'provider,gross_huf\n"a\nb",1.00\n')

    def test_round_half_up_in_csv(self):
        summary = {"a": Decimal("1.005")}
        self.assertEqual(to_csv(summary), "provider,gross_huf\na,1.01\n")

    def test_accepts_float_values(self):
        summary = {"a": 1.5}
        self.assertEqual(to_csv(summary), "provider,gross_huf\na,1.50\n")


class Integration(unittest.TestCase):
    def test_summarize_then_export(self):
        rows = [
            row(1, "2026-01-05", "openai", "100"),
            row(2, "2026-01-06", "anthropic", "200"),
            row(3, "2026-01-07", "openai", "50", status="failed"),
            row(4, "2026-01-08", "openai", "999", status="cancelled"),
            row(5, "2026-02-08", "openai", "999"),
        ]
        summary = summarize(rows, "2026-01")
        # openai: (100 + 50) * 1.27 = 190.50 ; anthropic: 200 * 1.27 = 254.00
        self.assertEqual(
            summary, {"openai": Decimal("190.50"), "anthropic": Decimal("254.00")}
        )
        self.assertEqual(
            to_csv(summary),
            "provider,gross_huf\nanthropic,254.00\nopenai,190.50\n",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
