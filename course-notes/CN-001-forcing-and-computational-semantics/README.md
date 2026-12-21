# CN-001 — Forcing, sheaves and computational semantics

**Status:** Course note, 2026-12-21. Established background and worked illustrations; no novelty claimed. Read before [FND-002](../../foundations/FND-002-resource-graded-security-semantics/) and [R-003](../../results/R-003-resource-graded-modalities/).

## Motivation

Ordinary categorical structure tells us which maps exist and compose. Logical semantics tells us what it means for a proposition to hold in a context. For a computational problem we must also distinguish what is true from what a bounded agent can establish or compute.

## 1. Heyting algebras and contextual truth

A Heyting algebra H is a bounded lattice in which for each p the map p∧(−) has right adjoint p⇒(−): r≤(p⇒q) iff r∧p≤q. Negation is p⇒⊥. Excluded middle p∨¬p=⊤ and double-negation elimination do not hold in general. A Boolean algebra is the special case in which excluded middle holds.

For a poset of possible contexts ordered by extension, an upward-closed subset describes persistent truth. The upward-closed subsets form a Heyting algebra with meet intersection, join union, and P⇒Q={w : every v≥w that belongs to P also belongs to Q}. In particular ¬P is the set of w from which no extension belongs to P.

Example: a root has two incomparable future states a,b, with P={a}. At the root neither P nor ¬P holds; each branch settles the question. This is not a statement about algorithmic undecidability or the probability of either branch.

## 2. Kripke necessity and execution categories

A category Σ can encode states and legal executions. Identity includes the present state; composition includes concatenated executions. Given a state predicate P, define Box(P)(w) iff P(v) for every arrow w→v. Its truth set is upward closed: if w→v and Box(P)(w), any continuation from v also gives a continuation from w. Reflexivity and transitivity give the familiar necessity laws Box(P)⇒P and Box(P)⇒Box(Box(P)). This construction does not assert that every predicate P is persistent.

If we restrict to a budget, the second law need not hold: in a three-state chain with unit-cost edges, a property may survive one step and fail two steps away. See R-003 for the correct graded composition law.

## 3. Lambert's estimator safety

Lambert (2021) models protocol states and executions as a category Σ and an estimator E:Σ→H taking values in a Heyting algebra with a consistency condition (in the powerset case one can think of nonempty sets of estimates). In the elementary version p is safe at w iff E(v)≤p for all w→v. The estimator must be noncontradictory; if two inconsistent propositions are both forced safe from states with a common continuation, the estimate at that continuation would be inconsistent.

More explicitly, in the powerset model let E(v) be nonempty at every v. If p∩q is empty and w1,w2 have arrows to w3, simultaneous safety would imply E(w3)⊆p∩q, a contradiction. Lambert's §3 intuitionistic generalization is Theorem 3.7; §8 supplies internal forcing semantics (Theorem 8.1) and the internal estimate-safety result (Theorem 8.7). This is an account of safety under stated protocol assumptions, not a proof of liveness or a cryptographic hardness result.

## 4. Presheaves, cosieves and sites

A presheaf on C is a functor C^op→Set. Covariant functors C→Set are sometimes called copresheaves, equivalently presheaves on C^op. A sieve on c in C is a family of arrows into c closed under precomposition. A cosieve on c is a family of arrows out of c closed under postcomposition, equivalently a sieve in C^op. Do not interchange the two without changing the base category and restriction maps.

A Grothendieck topology gives each object covering sieves satisfying maximality, pullback stability, and transitivity. A sheaf is a presheaf for which every compatible family of sections over a covering sieve uniquely amalgamates. In a site of forward histories (arrows from earlier to later), future extensions form cosieves; using those as covers requires a topology on the opposite history category (or another explicitly justified construction).

A sheaf topos has an internal intuitionistic logic; its subobject classifier provides contextual truth values, and its forcing semantics is interpreted relative to stages and covers. Sheafification, when available, is left adjoint to inclusion of sheaves into presheaves. It supplies a universal comparison, not a complexity guarantee. Neither the existence of the topology nor the resource cost of gluing follows solely from declaring which observations should count as covers.

## 5. Yoneda and the computational distinction

For a presheaf F:C^op→Set the Yoneda isomorphism Nat(C(−,c),F)≅F(c) maps a natural transformation α to α_c(id_c); conversely x∈F(c) determines the family f↦F(f)(x). The ordinary theorem describes naturality and representation, not the cost of computing components. A natural transformation may not be presented by a uniform algorithm; an extensional section may be expensive to evaluate.

NR-005 gives a concrete oracle example: a permutation has a unique extensional inverse, but a random permutation exposed only through forward queries requires exponentially many queries for constant average success. The cost depends on the access model, not on the existence of the inverse.

## 6. Research connections and exercises

- Draw the diagram of two states with a common continuation and prove the elementary powerset safety theorem above.
- In the three-state path, compute Box_1 and Box_2 for P={w,v}; explain why a fixed budget does not give a transitive accessibility relation.
- Given history arrows pointing forward, identify which category has sieves of future extensions. State the three topology axioms before proposing any liveness-based covers.
- For the one-object trivial site, show directly why every presheaf is a sheaf. Why is a singleton-valued presheaf terminal and automatically a sheaf?
- Describe the difference among existence of an inverse, computable inversion, inversion by one uniform PPT algorithm family, and negligible success of every PPT adversary. Read NR-003 for the quantifier issue.
- Study a meaningful sheaf of *candidate solutions* whose sections obey local compatibility, instead of declaring each fibre to be a singleton canonical solution. What extra effective representation is needed?

## Further reading

- Mac Lane and Moerdijk, *Sheaves in Geometry and Logic*, 1992.
- Awodey, Kishida and Kotzsch, *Topos Semantics for Higher-Order Modal Logic*, 2014 (cited by Lambert).
- Michael Lambert, [A Topos View of Blockchain Consensus Protocols](https://arxiv.org/abs/2111.07461), 2021, §§3–10.
- Stephan Felber, Bernardo Hummes Flores and Hugo Rincon Galeana, [A Sheaf-Theoretic Characterization of Tasks in Distributed Systems](https://arxiv.org/abs/2503.02556), 2025.
- [Programme-specific literature review](../../references/2026-12-21-topos-resource-semantics.md).
