"""A scheduler.pick javításainak unittest tesztjei.

Futtatás a block-01 mappából:
    python -m unittest test_scheduler -v
"""

import copy
import unittest

from scheduler import pick


def job(jid, priority, cost, state="queued"):
    return {"id": jid, "priority": priority, "cost": cost, "state": state}


class Basic(unittest.TestCase):
    def test_unavailable_returns_none(self):
        self.assertIsNone(pick([job("a", 1, 1)], False, 10))

    def test_empty_jobs_returns_none(self):
        self.assertIsNone(pick([], True, 10))

    def test_single_queued_job(self):
        self.assertEqual(pick([job("a", 1, 5)], True, 10), "a")

    def test_returns_id(self):
        self.assertEqual(pick([job("xyz", 3, 2)], True, 10), "xyz")

    def test_zero_cost_is_valid(self):
        self.assertEqual(pick([job("a", 1, 0)], True, 0), "a")


class Priority(unittest.TestCase):
    def test_higher_priority_wins(self):
        jobs = [job("low", 1, 1), job("high", 9, 1)]
        self.assertEqual(pick(jobs, True, 10), "high")

    def test_higher_priority_wins_regardless_of_order(self):
        jobs = [job("high", 9, 1), job("low", 1, 1)]
        self.assertEqual(pick(jobs, True, 10), "high")

    def test_tie_uses_input_order_first(self):
        jobs = [job("first", 5, 1), job("second", 5, 1)]
        self.assertEqual(pick(jobs, True, 10), "first")

    def test_tie_uses_input_order_first_when_later_listed(self):
        jobs = [job("a", 5, 1), job("b", 5, 1), job("c", 5, 1)]
        self.assertEqual(pick(jobs, True, 10), "a")

    def test_negative_priority_still_comparable(self):
        jobs = [job("a", -5, 1), job("b", -1, 1)]
        self.assertEqual(pick(jobs, True, 10), "b")


class StateFilter(unittest.TestCase):
    def test_only_queued_selected(self):
        jobs = [
            job("run", 100, 1, state="running"),
            job("done", 100, 1, state="done"),
            job("cancel", 100, 1, state="cancelled"),
            job("q", 1, 1, state="queued"),
        ]
        self.assertEqual(pick(jobs, True, 10), "q")

    def test_all_non_queued_returns_none(self):
        jobs = [job("a", 1, 1, state="running"), job("b", 2, 1, state="done")]
        self.assertIsNone(pick(jobs, True, 10))


class CostFilter(unittest.TestCase):
    def test_negative_cost_excluded(self):
        jobs = [job("neg", 100, -5), job("ok", 1, 5)]
        self.assertEqual(pick(jobs, True, 10), "ok")

    def test_only_negative_cost_returns_none(self):
        self.assertIsNone(pick([job("neg", 1, -5)], True, 10))

    def test_float_cost_excluded(self):
        jobs = [job("f", 100, 2.5), job("ok", 1, 5)]
        self.assertEqual(pick(jobs, True, 10), "ok")

    def test_whole_float_cost_excluded(self):
        # 5.0 float, nem int típus -> nem egész költség.
        self.assertIsNone(pick([job("f", 1, 5.0)], True, 10))

    def test_string_cost_excluded(self):
        jobs = [job("s", 100, "3"), job("ok", 1, 5)]
        self.assertEqual(pick(jobs, True, 10), "ok")

    def test_bool_cost_excluded(self):
        jobs = [job("b", 100, True), job("ok", 1, 5)]
        self.assertEqual(pick(jobs, True, 10), "ok")

    def test_none_cost_excluded(self):
        jobs = [job("n", 100, None), job("ok", 1, 5)]
        self.assertEqual(pick(jobs, True, 10), "ok")


class Budget(unittest.TestCase):
    def test_cost_equal_remaining_is_allowed(self):
        self.assertEqual(pick([job("a", 1, 10)], True, 10), "a")

    def test_cost_over_remaining_excluded(self):
        self.assertIsNone(pick([job("a", 1, 11)], True, 10))

    def test_budget_filters_then_priority(self):
        jobs = [job("big", 100, 50), job("fit", 1, 5)]
        self.assertEqual(pick(jobs, True, 10), "fit")

    def test_negative_remaining_returns_none(self):
        self.assertIsNone(pick([job("a", 1, 0)], True, -1))


class NoMutation(unittest.TestCase):
    def test_input_not_modified(self):
        jobs = [job("a", 5, 1), job("b", 5, 1), job("c", 9, 2)]
        before = copy.deepcopy(jobs)
        pick(jobs, True, 10)
        self.assertEqual(jobs, before)

    def test_input_order_not_modified(self):
        jobs = [job("low", 1, 1), job("high", 9, 1)]
        pick(jobs, True, 10)
        self.assertEqual([j["id"] for j in jobs], ["low", "high"])


class Combined(unittest.TestCase):
    def test_mixed_filters_and_tie(self):
        jobs = [
            job("run", 100, 1, state="running"),   # not queued
            job("neg", 100, -1),                    # negative cost
            job("over", 100, 99),                   # over budget
            job("t1", 5, 3),                        # eligible, tie
            job("t2", 5, 4),                        # eligible, tie (later)
            job("top", 7, 9),                       # eligible, highest
        ]
        self.assertEqual(pick(jobs, True, 10), "top")

    def test_tie_among_eligible_only(self):
        jobs = [
            job("ineligible", 5, 99),  # over budget, same priority
            job("first", 5, 1),
            job("second", 5, 2),
        ]
        self.assertEqual(pick(jobs, True, 10), "first")


if __name__ == "__main__":
    unittest.main(verbosity=2)
