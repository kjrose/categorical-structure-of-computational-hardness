# R-003 — Resource-graded modalities

**Status:** Working draft, 2026-12-21. Elementary deterministic benchmark; novelty unclaimed. Companion to [FND-002](../../foundations/FND-002-resource-graded-security-semantics/).

## Motivation and hypothesis

Lambert's forcing semantics for consensus safety uses every future execution. Ordinary Kripke necessity over a reflexive transitive relation is persistent. Can we retain that algebra while restricting continuations to a budget? A fixed budget is not generally transitive, which is precisely the feature we must keep.

## Formalization

Let C be a small category and c: Mor(C) → N satisfy c(id)=0 and c(g∘f) ≤ c(f)+c(g). Write R_b(w) for objects v accessible by at least one arrow f:w→v with c(f)≤b. For any set of states P (predicate p), let Box_b(P) = {w : R_b(w)⊆P}. This is a deterministic set-valued semantics, no probability or complexity lower bound assumed.

## Proposition 1 — Graded laws

For all nonnegative b,d and predicates p,q:

1. Box_b(p) implies p (identity is admissible).
2. If p implies q pointwise, then Box_b(p) implies Box_b(q).
3. Box_b(p∧q) is equivalent to Box_b(p)∧Box_b(q); the same holds for arbitrary intersections of predicates, including the empty intersection.
4. If b≤d, Box_d(p) implies Box_b(p).
5. Box_{b+d}(p) implies Box_b(Box_d(p)).

Proof: (1) by the identity; (2) and (3) by universal quantification; (4) by inclusion of admissible arrows. For (5), take f:w→v with c(f)≤b and g:v→u with c(g)≤d. The composite satisfies c(g∘f)≤b+d, so u satisfies p. Quantify over f and g. No classical excluded middle is necessary for these implications.

The zero-grade box equals the identity on all predicates only when the zero-cost reachability relation has no off-diagonal pairs. Zero-cost nonidentity endomorphisms are harmless for state predicates.

## Counterexample — Fixed-grade S4 fails

Take the free path category on w→v→u with generator cost 1 and additive path length. Let p hold at w and v but not u. Then Box_1(p)(w) is true: the only endpoints within one step are w and v. But Box_1(Box_1(p))(w) is false, since the one-step continuation to v can access u. The usual positive introspection axiom (4 of S4) is false for a fixed grade. The arrows of cost at most one do not form a subcategory.

The unbounded reachability operator, quantifying over every arrow, is reflexive and transitive and does satisfy the corresponding ordinary S4 laws in this set-valued setting. Recovering an unbounded operator does not legitimize swapping the asymptotic security quantifiers of NR-003.

## Proposition 2 — Exactly when the converse holds

For each w, let Q_{b,d}(w) be the union of R_d(v) over v∈R_b(w). Subadditivity gives Q_{b,d}(w)⊆R_{b+d}(w). For all predicates p,

$$
\Box_b\Box_d p \iff \Box_{b+d}p
$$

holds at w precisely when Q_{b,d}(w)=R_{b+d}(w).

Proof: membership in the left side says Q⊆P, and membership in the right says R⊆P. If there is an endpoint in R\Q, choose P=Q, giving a counterexample. Equality follows under an endpoint factorization condition: every endpoint reachable within b+d is reachable by a b-budget arrow followed by a d-budget arrow. It is sufficient that every such execution itself splits with the two bounds, but equality only requires an endpoint factorization.

Counterexample: two objects w,u with a single nonidentity arrow w→u of cost 2. For b=d=1, Q={w} and R={w,u}; the converse fails. Unit-step freely generated paths with length cost satisfy endpoint factorization for every pair of integer budgets, by splitting paths after at most b steps.

## Explanation and surviving results

Resource-sensitive arrows have a graded composition law rather than ordinary idempotence. This is a small but necessary design constraint for any forcing-style theory of computational hardness: a resource restriction is a structural part of composition, not a subcategory obtained by naively deleting costly arrows. Caveat: once cost depends on input, random outcomes, or state, the required bounds and closure must be formalized explicitly.

## The left adjoint and a missing law

**Elementary deduction.** On the same powerset define Reach_b(S) as the union of R_b(w) over w in S. Then

    Reach_b(S) ⊆ P   iff   S ⊆ Box_b(P).

Both sides say every endpoint from every w in S belongs to P. Thus Reach_b is left adjoint to Box_b for each b. Taking mates of Proposition 1 gives Reach_d ∘ Reach_b → Reach_(b+d). Its value on singletons recovers exactly the inclusion in Proposition 2. Consequently the two presentations have the same test for strictness.

**Established definition and comparison.** [Binder, Corfield, Orchard and Rajani, §6, Definitions 6.1–6.6](https://arxiv.org/abs/2608.09635) already use a family of adjunctions for potential and cost. Their model asks more of the cost functor, including graded multiplication and a unit. Try interpreting cost by Box and potential by Reach with addition on budgets. On the two-edge chain a new arrow of cost two from w to a fresh endpoint z, with no other nonidentity arrows incident to z, makes the required multiplication fail. Take P to contain every object except z. Then w belongs to Box_1(Box_1(P)) but not to Box_2(P). The added arrow is indivisible at budgets (1,1). The original unit-edge path by itself would not witness this failure.

Even if all budget splits are exact, the unit Id → Box_0 requires diagonal zero-cost reachability. Passing both tests supplies the indicated inequalities only. Checking strength and the rest of a model would be separate work. Neither the adjunction nor graded structure alone is a novelty claim.

## Which comonad is present?

**Elementary deduction.** Order predicates by inclusion, and order grades by reverse numerical order so a larger budget maps to a smaller budget. Each Box_b is a monotone endofunctor of the predicate poset. Proposition 1 gives natural comparisons

    Box_0 → Id                 Box_(b+d) → Box_b ∘ Box_d.

The budget inclusions give the action on grade arrows. These maps make the family an oplax monoidal functor to endofunctors under composition, using the graded-comonad convention. Naturality and the unit and associativity diagrams follow because parallel arrows in a poset agree. Neither invertibility of the comparisons nor a comonad on each fixed Box_b is required. Proposition 2 says exactly when the binary comparison is invertible. In the two-edge chain, the sublevel sets compose with addition even though a single budget fails positive introspection.

**Established theorem from literature.** Game comonads instead have a comultiplication G_k → G_k G_k at a fixed logical index. For example, a play is sent to the history of its prefixes. An Ehrenfeucht–Fraïssé index bounds rounds, a modal index bounds depth, and k reusable pebbles do not cap the total length of a play. Coalgebra existence measures tree-depth, synchronization-tree height or treewidth with the conventions in [Jakl, Proposition 2.5.4](https://kam.mff.cuni.cz/~jaklt/files/habilitation.pdf). Distinguish those decompositions from strategies G_k A → B and from implementation costs.

**Proposed experiment.** On unit-cost paths from a root, compare the endpoints of paths of length at most k with the endpoints of the depth-k modal unfolding. They coincide by construction. Now give a single edge cost two and set k = 1. Ordinary depth sees its endpoint and Box_1 cannot reach it. Any proposed comparison must explain this discrepancy. See the [fragment and resource comparison](../../references/2026-12-23-categorical-complexity-and-proof-capabilities.md).

## Open questions

- Extend to ordered monoids, vectors of resources, polynomial bound transformers, and composition with shared resources. Specify whether the cost is a witness, a minimum over implementations, or a worst-case bound.
- Develop a probabilistic semantics quantifying over admissible strategies and kernels, not just reachable endpoints. Establish exactly which graded laws survive; coupling, conditioning and adaptive choices must be accounted for.
- Investigate when this can be expressed as a graded modal doctrine or indexed category, with a resource-sound internal language rather than a merely extensional relabelling.
- Compare to graded modal logic and quantitative realizability before making novelty claims. Benchmark against [FND-002](../../foundations/FND-002-resource-graded-security-semantics/) and NR-003.

Prior art and context: Lambert, [arXiv:2111.07461](https://arxiv.org/abs/2111.07461), §§3, 6, 8, 10; Dal Lago and Hofmann, [Quantitative Models and Implicit Complexity](https://arxiv.org/abs/cs/0506079); [literature audit](../../references/2026-12-21-topos-resource-semantics.md).
