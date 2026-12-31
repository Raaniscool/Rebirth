import unittest

from mech0 import (
    TRUE_RULE,
    make_chain,
    make_initial_examples,
    make_locked_test,
    make_query_pool,
    oracle,
    predicts,
    run_trial,
)


class Mech0Tests(unittest.TestCase):
    def test_oracle_requires_a_closed_switch(self):
        closed = make_chain(2, switch_at=0, switch_closed=True)
        opened = make_chain(2, switch_at=0, switch_closed=False)
        self.assertTrue(oracle(closed))
        self.assertFalse(oracle(opened))

    def test_long_recursive_path(self):
        long_path = make_chain(8)
        self.assertTrue(oracle(long_path))
        self.assertTrue(predicts(TRUE_RULE, long_path))

    def test_near_miss_is_negative(self):
        broken = make_chain(8, broken_at=4)
        self.assertFalse(oracle(broken))
        self.assertFalse(predicts(TRUE_RULE, broken))

    def test_initial_examples_are_not_in_locked_test(self):
        initial_keys = {case.key() for case, _ in make_initial_examples()}
        test_keys = {case.key() for case in make_locked_test(90000)}
        self.assertFalse(initial_keys.intersection(test_keys))

    def test_locked_test_is_label_balanced(self):
        test = make_locked_test(90000)
        labels = [oracle(case) for case in test]
        self.assertEqual(len(labels), 96)
        self.assertEqual(sum(labels), 48)

    def test_query_and_locked_test_are_disjoint(self):
        query_keys = {case.key() for case in make_query_pool(10000)}
        test_keys = {case.key() for case in make_locked_test(90000)}
        self.assertFalse(query_keys.intersection(test_keys))

    def test_active_and_passive_get_same_query_budget(self):
        result = run_trial(seed=7, query_budget=3)
        self.assertEqual(result["query_budget"], 3)
        self.assertEqual(len(result["active_history"]), 3)
        self.assertEqual(len(result["passive_history"]), 3)

    def test_active_trial_reproducible(self):
        first = run_trial(seed=5, query_budget=3)
        second = run_trial(seed=5, query_budget=3)
        self.assertEqual(first["active_hypothesis"], second["active_hypothesis"])
        self.assertEqual(first["active_accuracy"], second["active_accuracy"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
