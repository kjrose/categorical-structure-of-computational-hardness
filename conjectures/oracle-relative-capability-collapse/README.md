# Research question: Oracle-relative capability collapse

**Status:** Working research direction; elementary benchmark propositions, not a claim of novel lower bounds or a resolution of P versus NP. 2026-12-21.

## Motivation

The initial cryptographic motivation is to characterize when structures in distinct computational regimes become equivalent after access to extra operations, information or computational assistance. The classical relativization phenomenon supplies a controlled laboratory: for some oracles P^O = NP^O, while for others P^O ≠ NP^O. We want to understand what changes in the morphisms, what forms of isomorphism are justified, and whether a structural obstruction can be independently evaluated.

Read [FND-001](../../foundations/FND-001-polynomial-time-reductions/README.md), [FND-002](../../foundations/FND-002-resource-graded-security-semantics/README.md), [NR-003](../../negative-results/NR-003-security-quantifiers/README.md), [NR-004](../../negative-results/NR-004-sparse-expansions/README.md), [NR-005](../../negative-results/NR-005-gluing-and-efficient-computation/README.md) and the [literature review](../../references/2026-12-21-categorical-uc-and-oracle-relativity.md).

## Hypothesis

A capability-indexed family of computational categories, together with explicit translations of realization witnesses, may describe the mechanisms by which resource limitations disappear or persist. The target is to identify nontrivial, independently motivated conditions for collapse or obstruction, not to relabel the unknown existence of efficient algorithms as category theory.

## Formalization: a minimal relativized reduction model

Fix a membership oracle O ⊆ `{0,1}*`, a fixed query-machine model, and standard uniform polynomial clocks including query construction. Define Red^O on languages over `{0,1}*`: a morphism L → M is a total uniform FP^O function f such that x ∈ L iff f(x) ∈ M. Composition is ordinary composition of functions. This follows the extensional definition in FND-001. If A ≤_T^p B, by a fixed polynomial-time oracle algorithm, every FP^A function is FP^B by query substitution. Consequently there is an identity-on-objects faithful functor Red^A → Red^B, generally not full. With explicitly witnessed grades, the substitution must also transport time, query count, query length and description bounds; this is a separate constructive obligation. On raw program presentations one must not assert strict functoriality without defining composition and equality of simulations.

The capability preorder is polynomial-time Turing reducibility of oracles. Use either actual oracle presentations with their reducibility preorder, or equivalence classes after quotienting by mutual reducibility; fix variance (more access means more admissible arrows). Ordinary oracle access is different from an adversarial black box, inverse operation, nonuniform advice, prover interaction, or low-degree-extension oracle. Generalizing the index requires definitions of each capability and its translation witnesses.

For a given O, let ThinRed^O denote the preorder category of the same languages with at most one arrow L → M, present exactly when L ≤_m^{p,O} M. Two opposite arrows constitute an isomorphism in this *thin* category; the composite arrows are necessarily identities. This expresses the proposed “category loop.” In Red^O itself the composites of two successful reductions need not be identity functions, so two-way reductions alone are not isomorphisms of the richer category.

## Elementary benchmark: collapse as a categorical loop

Fix the nontrivial easy language K = {1}. Restrict to nontrivial languages (neither empty nor universal), to avoid two exceptional degrees. For every such language L:

* If L is in P^O, the decision algorithm maps a member to 1 and a nonmember to 0, giving an arrow L → K.
* Conversely, a reduction L → K decides L in polynomial oracle time by following the reduction with the trivial test.
* For nontrivial L, choose one fixed member and one fixed nonmember. The membership test for K then yields a reduction K → L, irrespective of the complexity of L. This is existence of a finite constant program, not a uniform method for finding examples from an arbitrary description.

Thus L is in P^O iff L ≅ K in ThinRed^O. The literal loop is L → K → L with both composite arrows equal to identities in the preorder category.

Let Pcat^O and NPcat^O be the full subcategories of ThinRed^O on nontrivial languages in P^O and NP^O. Their inclusion is fully faithful by construction. The following are equivalent:

1. P^O = NP^O;
2. every object of NPcat^O is isomorphic to K;
3. the inclusion Pcat^O → NPcat^O is essentially surjective (hence a categorical equivalence).

Indeed if an NP^O language reduces to an easy P^O language, closure of P^O under polynomial oracle reductions puts it in P^O. Empty and universal languages already lie in P^O, so the restriction does not change the class equality. If P^O ≠ NP^O, an L in NP^O minus P^O has the arrow K → L but cannot have L → K: the candidate loop fails in precisely one direction.

By Baker–Gill–Solovay (1975), both scenarios occur for recursive oracles. The above is a categorical restatement of that established result, not an independent proof of the separation. A PSPACE-complete oracle A supplies a concrete collapse benchmark: P^A = NP^A = PSPACE by polynomial-space simulation of each bounded-size query and polynomial-space enumeration of nondeterministic branches. For the separation use the classical diagonal oracle construction; reproduce its proof with explicit missing-arrow witnesses in CN-006.

A collapse of classes does **not** establish equivalence of arbitrary categories of algorithms, interactive strategies, probability distributions, or security games. Nor does a mere abstract equivalence between two unmarked categories identify the intended language classes. The full-subcategory inclusion above is crucial. In the witnessed category, a useful refinement would exhibit actual forward/backward algorithms, prove the overhead of their compositions, and specify the equivalence relation under which the loop closes. Ordinary categorical equivalence alone can lose substantial computational information.

## Counterexample and explanation

Baker–Gill–Solovay prohibits turning an argument valid in every ordinary oracle world into an unconditional answer to P versus NP merely by changing the notation. A proposed obstruction depending only on the formal existence of the arrow, rather than independently inspectable structure, is circular. A proposed calculus that forces loops to close universally would contradict the separating oracle benchmark; one that forces them to fail universally would contradict the collapsing world.

The lower-bound analogue of a capability collapse is NR-005: for a uniformly random permutation P of n-bit strings, a forward-only query algorithm without oracle-dependent advice/preprocessing inverts an independent random challenge with probability at most (q+1)/2^n for q < 2^n. Adjoining inverse access makes exact inversion possible in one query. This is not an assertion that standard concrete primitives have identical complexity to random permutations. The simulator example in the literature review makes the change in realizability observable with a one-query verifier.

## Arthur–Merlin: another kind of computational capability

The prover is not a truthful oracle. For a public-coin two-message AM verifier V, the acceptance predicate depends on an input x, public random challenge r and prover response m(r). The quantifiers are completeness (for every yes-input there exists a prover strategy accepted with probability ≥ 2/3) and soundness (for every no-input every prover strategy is accepted with probability ≤ 1/3). An MA proof is sent before the verifier's randomness; the order matters. For interactive proofs additionally distinguish private/public randomness, transcript-dependent strategies, rounds, communication, and which party has oracle access.

Babai–Moran benchmark: constant-round AM collapses to AM(2). Shamir benchmark: IP = PSPACE, nonrelativizing in the usual oracle sense. A structure-preserving translation between proof systems would need to preserve acceptance/completeness/soundness and track verifier time, communication, randomness, rounds and permitted prover resources. A language-class equality alone provides no uniform translation of arbitrary proof descriptions nor a proof of categorical equivalence.

We can therefore study a separate category (or indexed family) of proof protocol presentations with explicit translations; the relation to Red^O, and a common resource semantics with witnessed security reductions, are research questions. Do not silently treat an all-powerful untrusted prover as an always-correct decision oracle.

## Q-O3 calibration after the December 23 review

**Established theorems from literature, preprints.** Test the proposed translation on three signatures, with independent choices of separating oracle where appropriate.

| Source → target | Ordinary oracle test | Data that must survive |
| --- | --- | --- |
| BQP → IP | [Bouland et al., Corollary 6.8](https://arxiv.org/abs/2609.25680v1) rules out all-oracle coverage | Coherent source queries, classical verifier queries and one unrestricted prover |
| BQP → MIP | [Aaronson et al., Theorem 18](https://arxiv.org/abs/2604.11952v2) works for each oracle | Noncommunicating provers and their local views |
| QMA → QCIP | [Cakan, Theorem 7](https://arxiv.org/abs/2610.03648v1) rules out all-oracle coverage | Quantum verification on both sides, a quantum witness versus polynomial classical interaction |

**Elementary deduction.** A construction defined on every source verifier in every ordinary oracle world that preserves the language, the gap and target polynomial resources would imply containment in every such world. The first and third rows contradict that consequence. A functor on presentations need not satisfy the premise. A translation that adds extension-oracle access changes the target.

**Proposed experiment.** Index the verifier, channels, initial state, visibility of messages and oracle types separately from numerical costs. Use [CN-006](../../course-notes/CN-006-relativization-and-proof-capabilities/README.md) to test the classical part. For a yes-input, identify an accepted target strategy. For a no-input, bound every legal target strategy. Test preservation under composition and charge both adapters. [EXP-001](../../experiments/EXP-001-linear-oracle-capabilities/README.md) has a trusted answer function and no untrusted strategy. It tests query cost only. No result for R-004, NR-006 or R-005 follows from these class comparisons.

## Surviving results and research programme

* The thin reduction category makes the collapse loop precise and provides a mandatory positive/negative calibration test.
* Change of ordinary oracle access induces faithful inclusion of extensional reductions when a polynomial oracle simulation exists; resource grades and implementation witnesses retain what the thin category loses.
* Distinguish changes of admissible morphisms from changes of objects, quotients, and proof semantics. Class membership can be represented by marked subcategories rather than inferred from a bare unmarked category.
* Compare Van Oosten's universal construction A[f] for partial combinatory algebras (unbounded relative recursion); a bounded analogue may require graded rather than ordinary universality. Compare algebrization and the sparse oracle counterexample before claiming any structural invariant.
* Resource-transported observational distance (planned R-004), failure of fixed-budget nonexpansiveness (planned NR-006), and simulator complexity (planned R-005) are the nearest concrete test cases. Retain the quantifier and uniformity safeguards of NR-003.

## Open questions

1. **Q-O1 (capability transport):** Construct a witnessed, graded category of oracle simulations and experimentally check how substitution transports query, time, space and description bounds. Formalize composition without losing witnesses.
2. **Q-O2 (collapse and obstruction):** Can an independently evaluable structural invariant certify the missing reverse arrow in a restricted oracle model, beyond simply invoking its known lower bound? Which obstructions disappear under inverse, SAT, or low-degree-extension access?
3. **Q-O3 (proof translation):** Formulate a category of public-coin interactive proof presentations whose translations explicitly preserve completeness and soundness; reproduce constant-round collapse. Which notion of equivalence captures its constructive content, not simply equality of recognized languages?
4. **Q-O4 (cryptographic transfer):** For two algebraically related games, can an independently specified capability and pair of efficient adapters transfer advantage in both directions with explicit loss and quantitative resource overhead? Treat auxiliary access, trapdoors and setup carefully.
5. **Q-O5 (relative realization and barriers):** Compare graded free-adjunction of a computational capability with relative realizability and effective section obstructions. Classify which proposed arguments relativize, algebrize, or require non-black-box information. Test both BGS worlds before considering unrelativized claims.

This is a research plan, not a proposed proof of P = NP or P ≠ NP. All of the elementary benchmarks require independent review before promotion into the numbered result series.
