"""Regression tests: run python -m unittest -v from this directory."""
import unittest
from collections import Counter

import experiment as exp


class LinearOracleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profiles, cls.spans = exp.rank_solver()

    def profile(self, vectors):
        return self.profiles[exp.mask_for(vectors)]

    def test_all_regimes(self):
        self.assertEqual(dict(exp.verify_all(self.profiles, self.spans)),
                         exp.EXPECTED_COUNTS)

    def test_examples(self):
        self.assertEqual(self.profile([4, 5, 6, 8]), (4, 4, 8, 16, 16))
        self.assertEqual(self.profile([4, 5, 8, 10]), (4, 4, 8, 8, 16))
        self.assertEqual(self.profile([4, 8]), (4, 4, 4, 4, 4))
        self.assertEqual(self.profile([5, 10]), (4, 4, 4, 4, 4))
        self.assertEqual(self.profile([4, 8, 5, 10]), (4, 4, 8, 8, 16))

    def test_full_rank_same_size(self):
        costs = Counter(exp.minimum_exact(p)
                        for m, p in enumerate(self.profiles)
                        if m.bit_count() == 4 and exp.rank(self.spans[m]) == 4)
        self.assertEqual(costs, {3: 96, 4: 216})

    def test_rank_counts_and_monotonicity(self):
        self.assertEqual(sum(exp.analytic_rank_counts().values()), 4096)
        for mask, p in enumerate(self.profiles):
            self.assertEqual(tuple(sorted(p)), p)
            self.assertTrue(all(4 <= a <= 16 for a in p))
            b = mask
            while b:
                bit = b & -b
                self.assertTrue(all(a >= z for a, z in zip(p, self.profiles[mask ^ bit])))
                b ^= bit

    def test_scalable_basis_pair(self):
        # Test n=4..6 with the independent decision-tree solver.
        for n in range(4, 7):
            nuisance = [1 << j for j in range(2, n)]
            A = [4, 1 ^ 4, 2 ^ 4, *nuisance[1:]]
            B = [*nuisance, 1 ^ sum(nuisance), 2 ^ 4]
            for basis in (A, B):
                self.assertEqual(exp.rank(exp.span(basis)), n)
                self.assertTrue(all(v not in exp.TARGET for v in basis))
            a = exp.tree_profile(A, n=n, max_budget=n)
            b = exp.tree_profile(B, n=n, max_budget=n)
            self.assertEqual(next(q for q, p in enumerate(a) if p == 1 << n), 3)
            self.assertEqual(next(q for q, p in enumerate(b) if p == 1 << n), n)


if __name__ == "__main__":
    unittest.main()
