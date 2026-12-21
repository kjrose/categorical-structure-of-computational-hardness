#!/usr/bin/env python3
"""EXP-001: exact linear-oracle capability profiles (Python 3.10+; stdlib).

Every regime is a subset of the 12 nonzero vectors outside U=span(e1,e2)
in GF(2)^4. Queries return parity of the selected vector with a uniformly
random hidden secret. Success is the probability of recovering both low bits.
Run: python experiment.py --output results
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

N = 4
TARGET = frozenset(range(4))
FORMS = tuple(range(4, 16))
REGIMES = 1 << len(FORMS)
SECRET_COUNT = 1 << N
MAX_BUDGET = N
ALL_SECRETS = (1 << SECRET_COUNT) - 1
EXPECTED_COUNTS = {
    (4, 4, 8, 16, 16): 2765,
    (4, 4, 8, 8, 16): 780,
    (4, 4, 8, 8, 8): 426,
    (4, 4, 4, 8, 8): 48,
    (4, 4, 4, 4, 4): 77,
}


def span(vectors):
    """Return the GF(2) span using integers as binary vectors."""
    basis = frozenset({0})
    for v in vectors:
        basis = basis | frozenset(w ^ v for w in basis)
    return basis


def rank(subspace):
    """Dimension of a subspace represented as a finite set."""
    return len(subspace).bit_length() - 1


def forms_for(mask):
    return tuple(v for i, v in enumerate(FORMS) if mask & (1 << i))


def mask_for(vectors):
    selected = set(vectors)
    return sum(1 << i for i, v in enumerate(FORMS) if v in selected)


def rank_solver():
    """Subset DP, using max |U intersect span(S)| at each at-most budget.

    Return per-regime optimal success numerators out of 16 and full spans.
    This solver uses subspace algebra, not adaptive decision trees.
    """
    spans = [frozenset({0})] * REGIMES
    best = [[1] * (MAX_BUDGET + 1) for _ in range(REGIMES)]
    for mask in range(REGIMES):
        if mask:
            b = mask & -mask
            v = FORMS[b.bit_length() - 1]
            W = spans[mask ^ b]
            spans[mask] = W | frozenset(w ^ v for w in W)
        size = mask.bit_count()
        if size <= MAX_BUDGET:
            best[mask][size] = len(TARGET & spans[mask])
        remaining = mask
        while remaining:
            b = remaining & -remaining
            best[mask] = list(map(max, best[mask], best[mask ^ b]))
            remaining ^= b
        for q in range(1, MAX_BUDGET + 1):
            best[mask][q] = max(best[mask][q], best[mask][q - 1])
    # |U|=4; 16/4=4 converts number of learned target cosets to count correct.
    return [tuple(4 * r for r in row) for row in best], spans


def tree_profile(vectors, n=N, target_bits=2, max_budget=MAX_BUDGET):
    """Independent adaptive decision-tree DP, not using rank or span.

    A belief state is the bitmask C of possible secrets. At a leaf, choose
    the most frequent target value. With a query, optimize the two branches
    separately and add their numbers of correctly guessed initial secrets.
    A deterministic optimal tree exists: randomness only mixes strategies.
    """
    count = 1 << n
    target_count = 1 << target_bits
    all_secrets = (1 << count) - 1
    parity_masks = [
        sum(1 << x for x in range(count) if (a & x).bit_count() & 1)
        for a in vectors
    ]
    target_masks = [
        sum(1 << x for x in range(count) if x & (target_count - 1) == y)
        for y in range(target_count)
    ]

    @lru_cache(None)
    def solve(C, q):
        best = max((C & T).bit_count() for T in target_masks)
        if q == 0 or best == C.bit_count():
            return best
        for M in parity_masks:
            low, high = C & ~M, C & M
            if low and high:
                best = max(best, solve(low, q - 1) + solve(high, q - 1))
                if best == C.bit_count():
                    break
        return best

    result = tuple(solve(all_secrets, q) for q in range(max_budget + 1))
    solve.cache_clear()
    return result


def gaussian_binomial(n, k):
    """Number of k-subspaces of GF(2)^n."""
    if not 0 <= k <= n:
        return 0
    top = bottom = 1
    for i in range(k):
        top *= (1 << n) - (1 << i)
        bottom *= (1 << k) - (1 << i)
    assert top % bottom == 0
    return top // bottom


def subspace_count(d, j, n=N, u=2):
    """Number of d-subspaces W with dim(W intersect U)=j, dim(U)=u."""
    if not 0 <= j <= min(d, u) or not 0 <= d - j <= n - u:
        return 0
    return (gaussian_binomial(u, j)
            * gaussian_binomial(n - u, d - j)
            * (1 << ((u - j) * (d - j))))


@lru_cache(None)
def generating_subsets(d, j):
    """Subsets of W outside U that span W, given dim(W)=d, dim(W cap U)=j.

    Count all subsets of W outside U, subtract those spanning each proper
    subspace V of W. Subspace incidence is counted using the Gaussian formula.
    """
    total = 1 << (((1 << d) - (1 << j)))
    for e in range(d):
        for k in range(min(e, j) + 1):
            multiplicity = subspace_count(e, k, n=d, u=j)
            if multiplicity:
                total -= multiplicity * generating_subsets(e, k)
    return total


def analytic_rank_counts():
    return {
        (d, j): subspace_count(d, j) * generating_subsets(d, j)
        for d in range(N + 1)
        for j in range(min(d, 2) + 1)
        if subspace_count(d, j) and generating_subsets(d, j)
    }


def minimum_exact(profile):
    return next((i for i, value in enumerate(profile) if value == SECRET_COUNT), None)


def verify_all(profiles, spans):
    counts = Counter(profiles)
    assert dict(counts) == EXPECTED_COUNTS, counts
    # Independent per-regime cross-check; not merely a histogram comparison.
    for mask, predicted in enumerate(profiles):
        actual = tree_profile(forms_for(mask))
        assert actual == predicted, (mask, actual, predicted)
        assert (minimum_exact(predicted) is not None) == (TARGET <= spans[mask])
        # An exact 3-query witness iff some nonzero quotient coset has >=3 forms.
        occupancy = Counter(v >> 2 for v in forms_for(mask))
        assert (minimum_exact(predicted) == 3) == any(c >= 3 for c in occupancy.values())
    assert sum(c for p, c in counts.items() if minimum_exact(p) == 3) == 4096 - 11**3
    observed = Counter((rank(W), rank(W & TARGET)) for W in spans)
    assert dict(observed) == analytic_rank_counts(), (observed, analytic_rank_counts())
    return counts


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    profiles, spans = rank_solver()
    counts = verify_all(profiles, spans)
    full = args.output / "regimes.csv"
    summary = args.output / "profiles.csv"
    ranks = args.output / "rank_counts.csv"
    write_csv(full,
              ("mask_hex", "query_forms_decimal", "number_of_queries", "rank",
               "intersection_dim", "min_exact_queries", "correct_q0", "correct_q1",
               "correct_q2", "correct_q3", "correct_q4"),
              ((f"{m:03x}", " ".join(map(str, forms_for(m))), m.bit_count(),
                rank(spans[m]), rank(spans[m] & TARGET),
                "impossible" if minimum_exact(p) is None else minimum_exact(p), *p)
               for m, p in enumerate(profiles)))
    write_csv(summary, ("correct_q0", "correct_q1", "correct_q2", "correct_q3",
                        "correct_q4", "regime_count"),
              ((*p, c) for p, c in sorted(counts.items(), reverse=True)))
    write_csv(ranks, ("rank", "intersection_dim", "regime_count"),
              ((d, j, c) for (d, j), c in sorted(analytic_rank_counts().items())))
    cost_counts = Counter(minimum_exact(p) for p in profiles)
    basis_counts = Counter(minimum_exact(p) for m, p in enumerate(profiles)
                           if m.bit_count() == N and rank(spans[m]) == N)
    manifest = {
        "dimension": N,
        "target_dimension": 2,
        "allowed_forms": list(FORMS),
        "regimes": REGIMES,
        "budgets": list(range(MAX_BUDGET + 1)),
        "exact_cross_checks": REGIMES * (MAX_BUDGET + 1),
        "min_exact_counts": {str(k) if k is not None else "impossible": v
                             for k, v in cost_counts.items()},
        "full_rank_four_form_counts": {str(k): v for k, v in basis_counts.items()},
        "sha256": {p.name: sha256(p) for p in (full, summary, ranks)},
    }
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                              encoding="utf-8")
    print(json.dumps(manifest, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
