# FND-001 — The category of polynomial-time reductions

**Status:** Working draft; foundational calibration, not a novelty claim. 2026-12-19.

## Motivation

The starting point is to study reductions themselves, rather than only the degree of a computational problem. What information is retained by the category, and what disappears when we forget the maps?

## Hypothesis and formalisation

Fix a binary alphabet and let Red have languages $A\subseteq\{0,1\}^*$ as objects. A morphism $f:A\to B$ is a total deterministic polynomial-time function on strings satisfying $x\in A$ if and only if $f(x)\in B$. Equality of morphisms is extensional. Identities and compositions are reductions; the output length of a polynomial-time function is polynomially bounded.

Write Red° for the full subcategory of nontrivial languages (neither empty nor universal). The reachability preorder is $A\le_m^p B$; quotienting by mutual reducibility gives the polynomial many-one degrees. An isomorphism in Red, in contrast, is a polynomial-time bijection with a polynomial-time inverse preserving membership (a p-isomorphism). These are established structural-complexity notions; the categorical dictionary is a useful benchmark, not new terminology for its own sake.

## Calibration results

**Proposition 1.** For nontrivial $B\in P$, $A\to B$ exists exactly when $A\in P$. If a reduction exists, compose it with a decider for $B$. Conversely, decide $A$ and output a fixed member or nonmember of $B$. Thus the nontrivial languages in P form a single degree, and are precisely the weakly initial objects of Red° (an object admitting a morphism to every object).

All NP-complete languages are mutually reducible. A monotone into a partially ordered set therefore takes the same value on every problem in either degree.

**Proposition 2.** A morphism in Red is monic exactly when its underlying function is injective. If $f(x)=f(x')$ for distinct inputs, those inputs have the same membership in the source language. Swapping them is a finite-modification polynomial-time endomorphism that witnesses failure of left cancellation. The converse follows from injectivity. Surjectivity suffices for epicity. If a point $y$ not in the image has another point of the same membership in the target, a finite modification at $y$ witnesses failure of right cancellation; the singleton-side exceptions must not be forgotten.

**Proposition 3.** Every nonempty hom-set between nontrivial languages is countably infinite. There are countably many finite programs. At least one side of the target is infinite; the corresponding source side is nonempty. Modify a reduction at one chosen input on that side to take any of infinitely many values of the appropriate membership. For trivial source objects the conclusion fails: Hom(universal language, singleton language) has just the constant map.

Tagged disjoint union represents a coproduct, once a polynomial-time pairing of two copies of the string universe has been fixed. Failure of the obvious AND-product projections does not establish nonexistence of categorical products; see [R-001](../../results/R-001-products-and-decidability/README.md).

## Explanation and surviving structure

The degree preorder forgets individual algorithms and p-isomorphism type. Some properties of Red can see more information than the degree, but they must be distinguished from algorithmically evaluable invariants. See [NR-001](../../negative-results/NR-001-computable-monotones/README.md) and [NR-002](../../negative-results/NR-002-complementation-symmetry/README.md).

The first review identified the literature on p-isomorphism (Berman–Hartmanis), categorical multivalued/search reductions (Pauly), and the Dialectica shape of witness reductions (Blass). These are reading and provenance tasks before any priority claim.

## A restricted comparison with an exact converse

**Established theorem from literature.** For fixed finite copresheaf promise templates P = (A,B) and Q = (A′,B′), [Hadek, Jakl and Opršal](https://doi.org/10.4230/LIPIcs.LICS.2026.54), Lemma 4.3 and Theorems 4.1 and 5.1, characterize the existence of a gadget reduction P → Q by a natural transformation Ran_{A′} B′ → Ran_A B. The latter is sufficient for a log-space reduction because the instance construction is effective with bounded template data.

**Elementary deduction.** [CN-005](../../course-notes/CN-005-csp-and-promise-csp/README.md) gives a log-space reduction for which a swap of binary inputs rules out the required natural transformation. Exactness depends on the chosen arrows. The comparison therefore answers a restricted version of the morphism-class question below. A promise problem needs designated yes and no sets and a map preserving both. Filling the promise gap arbitrarily would change the object.

## Open questions

- Which properties of hom-structure recover useful information beyond mutual reducibility, independently of solving the problem?
- Which structure must be added for promise, search and distributional problems?
- What morphism classes expose structural invariants without assuming their connection to unrestricted polynomial time?
- Which arguments actually relativize? This must be shown for the argument, not inferred merely from using categorical language.

**Literature leads:** Berman and Hartmanis, *On isomorphisms and density of NP and other complete sets* (1977); [Pauly, Many-one reductions and the category of multivalued functions](https://www.cambridge.org/core/journals/mathematical-structures-in-computer-science/article/abs/manyone-reductions-and-the-category-of-multivalued-functions/29D3FABE2F443BF027C3C558EF38E9C4); [Blass, Questions and answers](https://arxiv.org/abs/math/9309208). Precise statements and attribution to be checked against the originals.
