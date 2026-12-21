# EXP-001 — Linear oracle capability lattice

**Status:** Working experimental benchmark, 2026-12-21. Exact finite calculations and elementary proofs; not independently refereed. Part of the [oracle-relative capability-collapse programme](../../conjectures/oracle-relative-capability-collapse/README.md). This does not establish a new complexity-class separation.

## 1. Motivation

If two computational models differ only in which oracle operations are admissible, can we predict the availability, cost, or absence of a desired transformation from independently inspectable structure? In particular, is an abstract symmetry of the available operations enough to determine the cost? This is a finite laboratory for the resource-aware witnesses in FND-002 and the new oracle track. It studies one required realization arrow, not equivalence of whole categories or of complexity classes.

## 2. Fixed experimental model and validation rules

This is a follow-up verification of the exploratory pilot, **not** a preregistered discovery experiment. We fixed the finite model and expected pilot counts before the two independent solvers and analytic checks in this version.

- Secret x is uniform in V = GF(2)^4; no oracle-dependent advice, preprocessing, side channels, or other information about x is available.
- U = span(e1,e2) is the two-dimensional target subspace. Recover T(x) = (x1,x2).
- A query a returns the noiseless bit a·x, charged one query. The allowed forms are Q = V minus U, represented by integers 4 through 15 (least significant bit corresponds to e1).
- Each capability regime A is a publicly known subset of Q; all 2^12 = 4,096 masks are examined. No direct nonzero target-only query is allowed.
- An algorithm may select queries adaptively and use arbitrary local computation, but makes at most b oracle queries on every path, for b = 0,...,4. The objective is average probability of exact target recovery, over uniform x and algorithm randomness. No time-complexity claim is implicit.
- Success values are stored as exact integer numerators out of 16. Local computation is free and oracle calls have equal unit cost.

Hypothesis: a target-relative resource profile can distinguish capability regimes even when raw rank, generator count, or unmarked matroid cannot. The null comparison is whether equal-rank, equal-size bases have one universal profile.

## 3. Structural criterion (elementary benchmark)

For general dimension n, target U of dimension t, and known allowed parity forms A, put W(S) = span(S). The exact optimal success probability at budget b is

    p_b(A,U) = 2^( max_{S ⊆ A, |S| ≤ b} dim(U ∩ W(S)) - t ).

Proof. Fix a deterministic adaptive tree. A feasible transcript fixes the queried equations and hence determines a nonempty affine coset of W(S)^perp, where S is the set of forms along that path. Adaptivity does not add constraints beyond this transcript: choices are deterministic functions of prior replies. Under the uniform secret, the conditional distribution is uniform on that affine coset. The target's image on it has dimension t - dim(U ∩ W(S)); every possible target value has equal conditional probability. Thus the best conditional success is the reciprocal of this image size. Each path uses at most b distinct forms, giving the upper bound by maximizing over S. Conversely choose a maximizing S nonadaptively, query its forms and choose any consistent target value. The bound is attained. Randomized algorithms are mixtures of deterministic trees and cannot exceed it.

Consequently exact recovery is feasible iff U ⊆ span(A), and the least worst-case query budget for exact recovery is

    c(A,U) = min{|S| : S ⊆ A, U ⊆ span(S)},

with infinity if no such S exists. This also covers zero-error recovery because the uniform secret has full support. In this linear model, adaptivity cannot improve the optimal uniform-prior success for a worst-case query cap. This conclusion need not hold for nonlinear/noisy oracles or nonuniform secrets.

The rank formula is a target-marked invariant, not a proof of a general computational lower bound. For a single general nonzero target vector t, the optimum has the equivalent form min ||z||_0 subject to Qz=t, with allowed forms as columns of Q. This is minimum-weight syndrome decoding: its decision version is NP-complete in the general matrix/target model. The existence criterion alone is just a rank test. See Berlekamp, McEliece and van Tilborg (1978); that established hardness result is not an original result here.

## 4. Two independent solvers and analytic calibration

1. **Subspace solver:** subset DP computes GF(2) spans and maximizes the dimension of their intersection with U over subsets of the available queries of size at most b.
2. **Decision-tree solver:** without using linear ranks, a separate recurrence directly partitions the 16 possible secrets under each parity query. At a leaf the most frequent target value is the optimal guess. For nontrivial query partitions C0,C1 of the candidate set C, the recurrence maximizes solve(C0,b-1)+solve(C1,b-1) or the leaf score. This counts the number of correctly guessed secrets. Every one of the 20,480 mask/budget pairs is compared.
3. **Combinatorial check:** write W = span(A), d = dim W, j = dim(W ∩ U). The number of such d-subspaces is

       Gaussian(2,j) Gaussian(2,d-j) 2^((2-j)(d-j)).

   Select W ∩ U and the image of W in V/U; the remaining choices are graphs of maps into U/(W ∩ U). The number F(d,j) of subsets of W outside U spanning W is counted by subtracting proper-subspace generators from the 2^(2^d - 2^j) possible subsets, using the same subspace incidence formula inside W. This yields an independent count of each full-span rank/intersection class.

   Separately, a 3-query exact witness exists iff some nonzero coset of U in V contains at least three available forms. Three distinct forms in one coset have two independent differences in U; conversely exact recovery in at most three queries requires a span of dimension at most 3 with a 2-dimensional intersection with U, hence all queries lie in one nonzero quotient coset. A regime has no such coset iff it selects at most two of the four forms in each of three cosets. Thus the 3-query count is 2^12 - (1+4+6)^3 = 2,765.

## 5. Results (all exact)

| Correct secrets at b=0,1,2,3,4 (out of 16) | Regimes |
|---|---:|
| 4,4,8,16,16 | 2,765 |
| 4,4,8,8,16 | 780 |
| 4,4,8,8,8 | 426 |
| 4,4,4,8,8 | 48 |
| 4,4,4,4,4 | 77 |

Minimum exact budget: 3 for 2,765 regimes; 4 for 780; impossible for 551. There are 3,545 exact-capable regimes and 551 that remain obstructed with unlimited queries (because the full span misses a target direction).

| Full span rank | Target intersection dimension | Number of regimes |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 0 | 12 |
| 2 | 0 | 64 |
| 2 | 1 | 18 |
| 3 | 1 | 456 |
| 3 | 2 | 15 |
| 4 | 2 | 3,530 |

All three computations agree. In particular, among 312 four-query-form regimes of rank four, **96** need 3 queries to realize U and **216** need all 4. Equal span, size, and unmarked matroid do not determine the resource cost of a marked target.

### Explicit witnesses, obstructions and a scalable example

Let A={e3,e1+e3,e2+e3,e4} and B={e3,e1+e3,e4,e2+e4}. Both are bases of V and span the same space. The first realizes U in three queries; the second needs four, because the unique basis representations of e1 and e2 together use all four forms. For the general n≥4 construction, A consists of e3, e1+e3, e2+e3, and e4,...,en. B consists of e3,...,en, e1+e3+...+en, and e2+e3. Both are bases; no form lies in U. The two target coordinates have unique basis expansions. Their combined support has size 3 in A and n in B; the theorem therefore gives an exact 3 versus n query-cost separation. It is a constant-versus-linear bound in this query model, **not** a polynomial versus exponential time separation. The tests independently check n=4,5,6.

For an oracle synergy example, A0={e3,e4} and B0={e1+e3,e2+e4}. Their individual spans intersect U trivially, giving success 1/4 at all budgets. The union is B above, and achieves exact recovery at budget 4. This is an operational illustration of a joint capability revealing what neither component alone reveals; the result concerns the same underlying secret, not independent tensor-product systems.

## 6. Reproduce

Requires Python 3.10+ and the standard library. From this directory:

    python experiment.py --output results
    python -m unittest -v

The script runs both solvers and the analytic cross-checks. It writes:

- results/regimes.csv: all 4,096 masks, available forms, span rank, intersection dimension, minimum exact query budget and correct-secret counts for every budget;
- results/profiles.csv: aggregate five-profile counts;
- results/rank_counts.csv: aggregate rank/intersection counts;
- results/manifest.json: run parameters, counts, and SHA-256 digests.

The per-regime table is generated, rather than manually edited. SHA-256 digests from the verified run (UTF-8, LF):

| Generated file | SHA-256 |
|---|---|
| regimes.csv | f3fe4568e6fa397e333454d09fb4e30ec9632f152f6b3b2da2420dad5c63bfb7 |
| profiles.csv | 0083e5ea53bb53c089d61aabe7307250608f97298a762bd3e137ec266cc3b797 |
| rank_counts.csv | 67ead692ed645a8c83c23f2076dc4e94a9be3bcb0219e154490aa93b0f9335a1 |

Verified in Python 3.12.16: all 20,480 comparisons and five regression tests passed. No randomized trials, external data, or fitting.

## 7. Surviving results and open questions

- Oracle access can change the availability of a target realization arrow; adding a capability cannot worsen the profile. Full span and unmarked matroid type alone do not predict resource grades.
- A marked subspace plus the actual allowed forms determines the exact profile, even against adaptive queries in this model.
- The rank test is cheap; finding minimum supports can be computationally difficult in general.
- This is not a formal equivalence of actual algorithm categories. Recovering a target does not imply that the target alone reconstructs the entire oracle transcript, so an opposite arrow and its witnesses still need to be proved separately.
- Extend the same decision-tree solver to nonlinear truth-table queries, biased secret distributions and noisy access. Specifically seek adaptivity gaps, rank-based invariant failures and restricted transformations that preserve the whole success profile.
- Explore matroid contractions/deletions with a marked target, relative coding-theoretic parameters, and structural criteria for minimal capability augmentation. Evaluate against the exact solver rather than just naming the optimum.
- Independently review the formula, analytic counts, code, and comparisons with restricted parity-query complexity/syndrome decoding before claiming novelty.

## References

- Berlekamp, McEliece and van Tilborg, [On the inherent intractability of certain coding problems](https://doi.org/10.1109/TIT.1978.1055873), IEEE Transactions on Information Theory 24 (1978), 384–386.
- [Unambiguous Parity-Query Complexity](https://doi.org/10.1002/rsa.70010), relevant for parity-query decision trees and affine transcript cells; compare exact scope and hypotheses before any novelty claim.
- [Literature review: categorical UC, oracle relativity and interactive proofs](../../references/2026-12-21-categorical-uc-and-oracle-relativity.md).
