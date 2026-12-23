# NR-005 — Gluing does not imply efficient computation

**Status:** Working draft, 2026-12-21. Elementary categorical limitation and standard oracle-query benchmark. Not a claim of a new lower bound for an explicitly represented primitive. Related to [NR-003](../NR-003-security-quantifiers/), [NR-004](../NR-004-sparse-expansions/) and [FND-002](../../foundations/FND-002-resource-graded-security-semantics/).

## Motivation and hypothesis

Sheaves organize local observations and compatible global data. If a cryptographic problem is encoded as a section or lifting problem, it is tempting to believe that global existence or a successful sheafification construction supplies an efficient solver. From our original perspective the interesting issue is precisely the difference between the mathematical availability of a solution and its efficient accessibility.

**Hypothesis to reject:** existence (even uniqueness) of a global section of an extensional inversion problem, or ordinary sheaf gluing alone, provides a polynomial-time realization of that section.

## Formalization and counterexample

At each parameter n let X=Y={0,1}^n, N=2^n, and let π:X→Y be a permutation. Work first in Set. The graph Γ_π={(x,y):π(x)=y} projects bijectively onto Y. Its inverse is a unique section s:Y→Γ_π. The inverse function is obtained by projection onto X. Equivalently, on the trivial one-object site, where sheaves are sets, this is a uniquely split map of sheaves. Pointwise algebraic solvability and a coherent global section are both automatic.

Now change only the computational presentation: π is sampled uniformly among all N! permutations and provided by a forward evaluation oracle. The challenge y=π(x) for uniform x is independent of the choice of π as a marginal. An algorithm gets y, may perform at most q distinct forward queries adaptively, and outputs an x'. It has no inverse oracle, preprocessing, or advice about the sampled π.

**Query benchmark.** For 0≤q<N, the probability of success, over the permutation, target and algorithm randomness, is at most (q+1)/N (and at most 1 for all q). Fix the algorithm's random coins. Until the target is hit, the unseen preimage is uniform over the unqueried inputs by symmetry of the remaining permutations, conditional on the query transcript. The probability of hitting the target in q distinct queries is q/N for an algorithm padded to q queries; after a miss, a final unqueried guess has conditional success probability 1/(N−q). Consequently total success is at most q/N+(1−q/N)/(N−q)=(q+1)/N. Repeated queries confer no extra information. Averaging over random coins preserves the bound.

For any fixed polynomial q(n), this bound is negligible. Yet the extensional inverse exists uniquely for every sampled permutation. The lower bound is an oracle-model average-case result, not an unconditional lower bound on inversion for any explicit efficiently represented permutation, and it does not apply to adversaries with the inverse table or arbitrary preprocessing advice.

## Mechanism and surviving results

The extensional category records existence, not access to an implementation. It does not encode the query interface, the adversary class, or a cost of evaluating the section. An equivalent Set diagram can be presented with an inverse oracle (one extra query) or only a forward oracle; ordinary categorical existence cannot distinguish them. This is exactly the sort of lost structure that the original hash-function work was intended to recover.

Similarly, Yoneda's lemma identifies Nat(Hom_C(−,c),F) with F(c), but it does not provide an efficient representation or evaluation procedure for F(c). In ordinary Set the correspondence from a natural transformation to its section evaluates the component at id_c; one need not enumerate all counterfactual objects. If the component or identity evaluation is not effectively accessible, that is a limitation of the computational presentation, not a complexity theorem from Yoneda.

## What would suffice for an efficient section?

**Elementary deduction, deterministic evaluation on a set cover.** Fix a uniformly encoded family of maps p_n : E_n → X_n and covers of X_n by U_(n,i). On each piece suppose s_(n,i) is a section, with equal values on overlaps in the same output representation. Assume a single algorithm given (1^n, x) returns a valid piece index i containing x within a polynomial bound t(N), where N is input length. A second single algorithm evaluates s_(n,i)(x) in time u(N + |i|) for a nondecreasing polynomial u. Include all setup, encoding and access costs, with no additional advice.

The composite evaluates the glued section in time at most t(N) + u(N + t(N)) plus encoding overhead, since the index must be written. Agreement gives independence of the chosen piece and the section equation follows on that piece. Conversely a uniform global evaluator restricts to any valid piece simply by ignoring i. This converse supplies no selector. With a selector given, uniform local evaluation of the fixed compatible family and uniform evaluation of its amalgamation are equivalent. Separate per-piece programs would not suffice for this argument.

This concerns pointwise evaluation with a promised legal input, not production of an entire table or a general theorem about sheafification. [Abramsky, Propositions 5.1–5.2](https://arxiv.org/abs/2206.12156) and [Felber, Hummes Flores and Rincon Galeana, Theorem 20](https://arxiv.org/abs/2503.02556) specify what compatible data mean in two other settings. Neither supplies the selector assumed here.

**Fibre check.** In the oracle example the presentation includes the whole sampling experiment, allowed queries and when the program is fixed. Forget the interface while retaining the same distribution of graphs. At one query the two access policies have different best average success for N > 2. This comparison fixes the algorithm before sampling. Optimizing separately for each sampled graph would permit hard-coding. See the [observation test](../../references/2026-12-23-categorical-complexity-and-proof-capabilities.md).

## A caution arising from the 2026 consensus preprint

Hernández and Sánchez-Soto, [A Topos-Theoretic Interpretation of Blockchain Systems](https://arxiv.org/abs/2606.19519), §§2–5, propose relating consensus to sheafification. Their global ledger-state presheaf in §3.2 is a singleton at each partial history, hence is isomorphic to the terminal presheaf and already a sheaf for any Grothendieck topology on the specified base. Its sheaf condition alone places no constraint on which fork a protocol chooses or whether observers can agree. A theorem identifying sheafification of local views with that object requires an independently justified site and an actual natural comparison satisfying the appropriate universal property; a further theorem is needed to realize it by a feasible algorithm. We also need to resolve their use of covers made of forward extensions (sieves in the opposite category) while defining presheaves contravariantly on the original history category. See the [citation audit](../../references/2026-12-21-topos-resource-semantics.md) for scope and details. This is a technical reading question, not a claim about the authors' intent.

## Open questions

- Can a site together with an effective resource-indexed presentation distinguish an extensional section from a section realizable by a uniform, polynomial-time family?
- How can gluing maps or witnesses record resource costs and compatible strategy choices? Which maps preserve these costs?
- Can a computable invariant bound the resource needed for lifting or gluing, rather than simply restating the cost of the optimum algorithm?
- Benchmark any candidate on the permutation oracle above, on easy explicit bijections, on oracle access with inversion enabled, and on the quantifier and sparse-expansion counterexamples already in the repository.
- What weaker local-to-global obstruction can be transferred to cryptographic games under resource-aware reductions? This is investigated in [the efficient section research question](../../conjectures/efficient-section-obstructions/).

No classical hardness conjecture is settled by these observations. The comparison with ordinary sheaf theory motivates a resource-sensitive semantics rather than suggesting that existing cohomological obstructions automatically prove cryptographic hardness.
