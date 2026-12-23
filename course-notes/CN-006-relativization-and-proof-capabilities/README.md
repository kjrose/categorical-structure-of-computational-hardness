# CN-006 — When a proof translation survives oracle access

**Course note · 23 December 2026.** This installment covers ordinary relativization, algebrization and interactive proofs. Natural proofs remain separate reading. See the [source register](../../references/2026-12-23-categorical-complexity-and-proof-capabilities.md) and [oracle research question](../../conjectures/oracle-relative-capability-collapse/README.md).

## What is being translated?

Start with a language or a disjoint yes/no promise, an oracle and its query interface for each party, a uniform verifier, legal initial states, a message schedule and each party's view at each move. A strategy can depend on the input, allowed oracle and observed history. It cannot condition a reply on a hidden random choice. For example, in a classical multiprover protocol the same prover must act consistently at two global histories with the same local view.

Fix a polynomial verifier clock, query count and length, round and communication bounds, witness size, randomness, any advice or setup and the prover model. A single unbounded prover and several noncommunicating provers have different rules. Let v(x) be the supremum of acceptance over legal strategies. For yes-inputs require **some** strategy with acceptance at least c. For no-inputs require **every** strategy to have acceptance at most s, where c > s. Use c = 2/3 and s = 1/3 below. If the supremum need not be attained, retain the existential statement explicitly.

**Proposed experiment, specification.** Use separate indices for the rules and monotone resource bounds within a fixed set of rules. A candidate translation supplies a uniform verifier transformation, a completeness witness transformation and a soundness argument against *all* target strategies, with resulting thresholds and costs. Record how setup and oracle queries are translated. On composition substitute the second budget map into the first output and verify the intermediate gap hypotheses. Do not assume copying of a quantum witness. A class inclusion alone supplies none of this extra data. For deterministic proof surjections the comparison is Cook–Reckhow Definition 1.5, a polynomial-time map g satisfying f₂(g(p)) = f₁(p).

## Three controls

**Established theorem from literature.** Baker–Gill–Solovay Theorems 1–3 give both P = NP and P ≠ NP in different recursive oracle worlds. In the thin category, reduction to {1} decides a nontrivial language, while any decider yields the reduction by emitting a fixed yes/no string. This restates membership in relative P. It does not identify strategies. Babai–Moran Theorem 3 gives fixed public-coin round collapse. The proof changes protocols, so it does not justify reordering moves in an unchanged acceptance table.

### One classical prover versus several

**Established theorem from literature, preprint.** [Bouland, Huang, Natarajan, Shalit and Tal](https://arxiv.org/abs/2609.25680v1), Corollary 6.8. For some Boolean oracle O, a language in BQP^O lies outside IP^O. The classical verifier is polynomial time, the prover unrestricted. Here is the chain of dependencies for the separation.

1. Lemma 5.1 and Appendix A distinguish signed Forrelated Gaussians from uniform signs with polynomial time and constantly many coherent queries. For N = 2^n the outer probability of a bad block is O(1/N). The inner acceptance thresholds are over the verifier's own run.
2. §4.2 and Lemma 4.2 use relativizing public coins. The verifier can defer queries and check the reconstructed transcript. Average over fresh challenges and maximize over replies at each public history. A final adaptive decision tree is represented by a maximum of affine path scores, penalizing inconsistent answers. For r messages, message length and queries bounded by L, depth is at most r+1 and fan-in at most 2^L. This extends the one-query model of Aiello–Goldwasser–Håstad §5.
3. Lemma 6.1 replaces maxima by log-sum-exp. The resulting convex extension has controlled gradient and Hessian sums. At depth d the error is at most dL log(2)/λ. Appendix B explains why small derivatives without convexity would be insufficient.
4. Lemma 6.3 controls smoothing of signs by conditioning on the signs and correlated part, with independent Gaussian noise remaining. Lemma 6.5 interpolates the covariance using the mixed second derivatives. Theorem 6.4 makes this comparison uniform under a common shift. Corollary 6.6 halves the independent variance successively and controls the final sign disagreements.
5. Off-diagonal covariances are bounded by 1/√N. With smoothing width N^(−1/8), λ its reciprocal and logarithmically many hybrids, Corollary 6.7 gives exponentially small difference of **expected optimal acceptance** for polynomial d,L. A protocol meeting the gap on all good blocks could not have this property.
6. Appendix C encodes random unary membership in independent oracle blocks. Freeze all other relevant blocks when applying the bound. Choose successive lengths beyond the earlier verifiers' query reach. For a fixed verifier the conditional probability of meeting the correct threshold at a fresh length is at most 4/5 for large lengths. Countably many verifiers are excluded. The quantum error probabilities are summable and a finite initial segment can be hard-coded. This turns a distributional statement into one fixed-oracle separation.

**Where ordinary relativization fails.** The negative proof above does not select one required technique for every positive proof. In the usual unrelativized route BQP ⊆ PSPACE = IP, polynomial-space simulation with polynomial-length queries can still access Boolean oracle bits. The difficult direction is PSPACE to IP. Arithmetization produces a final evaluation at field points that need not be Boolean. The explicit formula can be evaluated there. Ordinary access to an arbitrary Boolean oracle does not provide the corresponding low-degree extension values. Aaronson–Wigderson Theorem 3.7 gives the polynomial-query-length source inclusion with an extension oracle on the IP side. Mark that change of interface.

**Established theorem from literature, preprint.** [Aaronson, Natarajan, Tal and Villányi](https://arxiv.org/abs/2604.11952v2), Theorems 10 and 18, give BQP^O ⊆ MIP^O for every O via an adaptive PCP. At the separating oracle this puts a language in MIP^O outside IP^O. Independent maximization at each global transcript could let a prover use another prover's private view. Maximizing over entire tables instead loses the fan-in bound (§3.2 of Bouland et al.). The number and information sets of provers therefore belong in the model.

### A quantum verifier on both sides

**Established theorem from literature, preprint.** [Cakan](https://arxiv.org/abs/2610.03648v1), §§3.2–3.3, Theorems 4, 6 and 7. A classical Boolean oracle still admits coherent queries by the uniform polynomial-time quantum verifier. QMA supplies one polynomial-qubit state, allowed to depend on x and O. QCIP permits polynomial classical communication and polynomially many messages with an unrestricted prover, retaining private quantum verifier memory. QCIP[1] is QCMA. Under initial independence, Lemma 1 replaces a privately quantum prover on the classical channel by transcript-dependent classical randomization.

Theorem 4 is distributional. Theorem 6 gives a promise separation, with just one classical query for the QMA verifier in that construction. Theorem 7 fixes an oracle and a unary language in QMA^O outside QCIP^O. The verifier's computational type can therefore be held fixed while the witness channel matters. Ordinary QMA ⊆ PSPACE = IP ⊆ QCIP remains consistent. AM is the simpler test of move order. Cakan is the stronger test of channel replacement.

## What the oracle rules out

**Elementary deduction.** Suppose that for every ordinary oracle O a proposed construction is defined on every valid relative source verifier and yields a uniform, polynomially bounded target verifier for the same language at that O, preserving both proof quantifiers and a valid target gap. Then source membership implies target membership for every O, by applying the construction to the witnessing verifier. Taking the separating O contradicts this implication for BQP → IP and separately for QMA → QCIP. Even existence in each fibre would suffice for this contradiction.

The hypothesis is total, membership-preserving transport at the specified interfaces. Naturality alone does not supply it. A partial translation, a translation on a smaller fragment, an extension-oracle target or a construction only in the ordinary world is outside the argument. This does not exclude a functor modelling the *failure* of transport.

## A finite laboratory for views

**Elementary deduction.** Fix a deterministic acceptance table a(x,r,m) with a uniform challenge r. The best blind reply has value max_m E_r a. A reply seeing r attains E_r max_m a. The former is at most the latter. Equality holds exactly when a single message attains every row maximum on the support. To see necessity, choose a best blind message. The expectation of its nonnegative row deficits is zero only if each supported deficit vanishes. The same test applies within each cell of a partition describing a partial view.

**Verified finite computation.** Input 1 is yes and 0 is no. There is no oracle, advice or setup. The verifier uses two fair bits, one four-valued reply and either reveals the challenge first or receives the reply first. All four blind messages and 256 public response functions are enumerated. Random mixtures cannot improve the optimum.

| Rule | Blind yes | Blind no | Public yes | Public no |
| --- | ---: | ---: | ---: | ---: |
| On yes require m = 0, on no require m = r | 1 | 1/4 | 1 | 1 |
| On yes require m = r, on no reject | 1/4 | 0 | 1 | 0 |

Revealing the challenge in the first rule loses soundness. Hiding it in the second loses completeness. Both failures concern the unchanged verifier predicate. They imply no separation of language classes. Run with Python 3 and assertions enabled.

```python
from itertools import product
from fractions import Fraction

R = range(4)
def values(accept, x):
    def score(response):
        return Fraction(sum(accept(x, r, response[r]) for r in R), 4)
    blind = max(score((m,) * 4) for m in R)
    public = max(score(t) for t in product(R, repeat=4))
    assert public == Fraction(sum(max(accept(x, r, m) for m in R)
                                  for r in R), 4)
    return blind, public

first = lambda x, r, m: m == (0 if x else r)
second = lambda x, r, m: bool(x) and m == r
assert values(first, 1) == (1, 1)
assert values(first, 0) == (Fraction(1, 4), 1)
assert values(second, 1) == (Fraction(1, 4), 1)
assert values(second, 0) == (0, 0)

# Restricted growth strings give one labelling per partition.
def views(prefix=(0,)):
    if len(prefix) == 4:
        yield prefix
    else:
        for new in range(max(prefix) + 2):
            yield from views(prefix + (new,))

parts = list(views())
assert len(set(parts)) == len(parts) == 15
def refines(fine, coarse):
    return all(fine[i] != fine[j] or coarse[i] == coarse[j]
               for i in R for j in R)

for test, x in product((first, second), (0, 1)):
    scores = {}
    for p in parts:
        cells = range(max(p) + 1)
        via_cells = sum(max(sum(test(x, r, m) for r in R if p[r] == c)
                            for m in R) for c in cells)
        via_tables = max(sum(test(x, r, t[p[r]]) for r in R)
                         for t in product(R, repeat=len(cells)))
        assert via_cells == via_tables
        scores[p] = Fraction(via_tables, 4)
    assert all(scores[f] >= scores[c] for f in parts for c in parts
               if refines(f, c))
    assert all(v == (Fraction(len(set(p)), 4) if (test is first and x == 0) or (test is second and x == 1) else x)
               for p, v in scores.items())
```

**Verified finite computation.** Across all 15 partitions and both inputs of both rules, the cellwise calculation agrees with enumeration and is monotone under refinement. For the two cases requiring m = r, the optimal probability is the number of nonempty cells divided by four. Each cell can match exactly one challenge. This tests information flow independently of the trusted linear query model in EXP-001.
