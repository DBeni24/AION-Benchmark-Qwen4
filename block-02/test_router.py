"""A router.route unittest tesztjei.

Futtatás a block-02 mappából:
    python -m unittest test_router -v
"""

import copy
import unittest

from router import route


def prov(name, local=False, vision=False, enabled=True, cost=1, quality=0.5, free_left=0):
    return {
        "name": name,
        "local": local,
        "vision": vision,
        "enabled": enabled,
        "cost": cost,
        "quality": quality,
        "free_left": free_left,
    }


def task(private=False, vision=False, max_cost=1000, min_quality=0):
    return {
        "private": private,
        "vision": vision,
        "max_cost": max_cost,
        "min_quality": min_quality,
    }


class Basic(unittest.TestCase):
    def test_empty_providers_returns_none(self):
        self.assertIsNone(route(task(), []))

    def test_single_valid_provider(self):
        self.assertEqual(route(task(), [prov("a")]), "a")

    def test_returns_name_string(self):
        self.assertEqual(route(task(), [prov("openai")]), "openai")

    def test_no_eligible_returns_none(self):
        self.assertIsNone(route(task(), [prov("a", enabled=False)]))


class Exclusions(unittest.TestCase):
    def test_disabled_excluded(self):
        providers = [prov("off", enabled=False, cost=1), prov("on", cost=2)]
        self.assertEqual(route(task(), providers), "on")

    def test_private_excludes_non_local(self):
        providers = [prov("cloud", local=False, cost=1), prov("local", local=True, cost=2)]
        self.assertEqual(route(task(private=True), providers), "local")

    def test_private_all_non_local_returns_none(self):
        self.assertIsNone(route(task(private=True), [prov("cloud", local=False)]))

    def test_non_private_allows_non_local(self):
        self.assertEqual(route(task(private=False), [prov("cloud", local=False)]), "cloud")

    def test_vision_excludes_no_vision(self):
        providers = [prov("novision", vision=False, cost=1), prov("vision", vision=True, cost=2)]
        self.assertEqual(route(task(vision=True), providers), "vision")

    def test_vision_all_no_vision_returns_none(self):
        self.assertIsNone(route(task(vision=True), [prov("a", vision=False)]))

    def test_non_vision_allows_no_vision(self):
        self.assertEqual(route(task(vision=False), [prov("a", vision=False)]), "a")

    def test_cost_over_max_excluded(self):
        self.assertIsNone(route(task(max_cost=5), [prov("a", cost=6)]))

    def test_cost_equal_max_allowed(self):
        self.assertEqual(route(task(max_cost=5), [prov("a", cost=5)]), "a")

    def test_quality_below_min_excluded(self):
        self.assertIsNone(route(task(min_quality=0.8), [prov("a", quality=0.5)]))

    def test_quality_equal_min_allowed(self):
        self.assertEqual(route(task(min_quality=0.5), [prov("a", quality=0.5)]), "a")


class FreeQuota(unittest.TestCase):
    def test_free_nonlocal_exhausted_excluded(self):
        self.assertIsNone(route(task(), [prov("a", local=False, cost=0, free_left=0)]))

    def test_free_nonlocal_negative_left_excluded(self):
        self.assertIsNone(route(task(), [prov("a", local=False, cost=0, free_left=-1)]))

    def test_free_nonlocal_with_left_allowed(self):
        self.assertEqual(route(task(), [prov("a", local=False, cost=0, free_left=5)]), "a")

    def test_free_local_exhausted_still_allowed(self):
        # A szabály csak nem helyi szolgáltatóra vonatkozik.
        self.assertEqual(route(task(), [prov("a", local=True, cost=0, free_left=0)]), "a")

    def test_paid_nonlocal_exhausted_left_allowed(self):
        # Nem ingyenes (cost > 0), így a free_left szabály nem alkalmazandó.
        self.assertEqual(route(task(max_cost=10), [prov("a", local=False, cost=5, free_left=0)]), "a")

    def test_free_nonlocal_exhausted_falls_to_paid(self):
        providers = [
            prov("free", local=False, cost=0, free_left=0),
            prov("paid", local=False, cost=5, free_left=0),
        ]
        self.assertEqual(route(task(max_cost=10), providers), "paid")


class Ordering(unittest.TestCase):
    def test_smallest_cost_wins(self):
        providers = [prov("expensive", cost=5), prov("cheap", cost=3)]
        self.assertEqual(route(task(), providers), "cheap")

    def test_cost_beats_quality(self):
        providers = [prov("lowcost_lowq", cost=2, quality=0.1), prov("highcost_highq", cost=3, quality=0.9)]
        self.assertEqual(route(task(), providers), "lowcost_lowq")

    def test_equal_cost_higher_quality_wins(self):
        providers = [prov("lowq", cost=3, quality=0.5), prov("highq", cost=3, quality=0.9)]
        self.assertEqual(route(task(), providers), "highq")

    def test_quality_beats_name(self):
        providers = [prov("alpha", cost=3, quality=0.5), prov("zeta", cost=3, quality=0.9)]
        self.assertEqual(route(task(), providers), "zeta")

    def test_equal_cost_quality_name_ascending(self):
        providers = [prov("beta", cost=3, quality=0.5), prov("alpha", cost=3, quality=0.5)]
        self.assertEqual(route(task(), providers), "alpha")

    def test_name_ascending_three(self):
        providers = [prov("c", cost=1, quality=0.5), prov("a", cost=1, quality=0.5), prov("b", cost=1, quality=0.5)]
        self.assertEqual(route(task(), providers), "a")


class NoMutation(unittest.TestCase):
    def test_inputs_not_modified(self):
        providers = [prov("b", cost=2), prov("a", cost=1)]
        t = task()
        before_p = copy.deepcopy(providers)
        before_t = copy.deepcopy(t)
        route(t, providers)
        self.assertEqual(providers, before_p)
        self.assertEqual(t, before_t)


class Combined(unittest.TestCase):
    def test_private_vision_budget_quality(self):
        providers = [
            prov("cloud", local=False, vision=True, cost=1, quality=0.9),   # not local
            prov("localnovision", local=True, vision=False, cost=1, quality=0.9),  # no vision
            prov("localvision_expensive", local=True, vision=True, cost=99, quality=0.9),  # over budget
            prov("localvision_lowq", local=True, vision=True, cost=1, quality=0.1),  # low quality
            prov("localvision_ok", local=True, vision=True, cost=2, quality=0.8),
        ]
        t = task(private=True, vision=True, max_cost=10, min_quality=0.5)
        self.assertEqual(route(t, providers), "localvision_ok")

    def test_all_excluded_returns_none(self):
        providers = [
            prov("a", enabled=False),
            prov("b", cost=99),
            prov("c", quality=0.01),
        ]
        t = task(max_cost=10, min_quality=0.5)
        self.assertIsNone(route(t, providers))


if __name__ == "__main__":
    unittest.main(verbosity=2)
