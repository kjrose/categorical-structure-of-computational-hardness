# Reader's Guide

This is the entry point for an active, developing mathematical research programme. Each numbered note is a working draft. Start with the [README](README.md) for the motivation, then choose a route through the actual mathematics.

## The central question

When can structure-preserving transformations tell us something substantive about computational hardness? Category theory describes composition and obstructions; model theory describes definability and interpretations; cryptography supplies the challenge of quantifying efficient adversaries correctly.

The programme starts with calibration and negative results, rather than claiming a new lower-bound method. The [roadmap](ROADMAP.md) distinguishes existing notes, open questions and planned background material.

## Core reading path

**Start here for the original intuition:** [Hash functions as morphisms](cryptographic-primitives/README.md). The lost paper's motivating ideas are reconstructed here: efficient probabilistic morphisms, the distinction between three hash security games, equivalence via matching resource-aware diagrams, and a conditional counterexample showing why ordinary categorical isomorphism is too weak. Then proceed to the numbered foundational notes below.

1. **[FND-001 — The category of polynomial-time reductions](foundations/FND-001-polynomial-time-reductions/README.md).** Define the objects and arrows, then see what the reachability preorder forgets.
2. **[NR-001 — Computability limitations of monotone invariants](negative-results/NR-001-computable-monotones/README.md).** Understand degree collapse and the Rice-type argument, including what these do not rule out.
3. **[NR-002 — Complementation symmetry](negative-results/NR-002-complementation-symmetry/README.md).** See why acceptance polarity matters and why witness structure is a promising extension.
4. **[R-001 — Categorical products and decidability](results/R-001-products-and-decidability/README.md).** A concrete structural theorem: existence of a categorical self-product forces decidability.
5. **[R-002 — Affine reduction orders and hyperplane reconstruction](results/R-002-affine-reductions/README.md).** A deliberately restricted laboratory with exact finite invariants, explicit counterexamples, and a reproducible computation. Read this if you want to see the programme work on a tractable mathematical problem.
6. **[NR-003 — Loss of security quantifiers](negative-results/NR-003-security-quantifiers/README.md).** Cryptographic security is not a pointwise maximum over all polynomial-time algorithms.
7. **[NR-004 — Sparsity and generic computational hardness](negative-results/NR-004-sparse-expansions/README.md).** The expansion of a mathematical structure can expose concentrated information even when the added relation is sparse.

The first four notes form the foundational narrative. The last three can be read independently with the baseline definitions.

## Specialist routes

| Background or interest | Suggested route |
| --- | --- |
| Category theory | FND-001 → NR-002 → R-001 → NR-001 |
| Complexity and computability | FND-001 → NR-001 → NR-002 → R-001 |
| Combinatorics and finite algebra | R-002, then NR-001 for the contrast with unrestricted reductions |
| Cryptography | [Hash functions as morphisms](cryptographic-primitives/README.md) → NR-003 → NR-004 → R-002; then FND-001 for reductions |
| Model theory and logic | NR-002 → NR-004 → the model-theoretic roadmap |

The planned course notes CN-001–007 will fill in mathematical background where needed. Their identifier list and intended scope are in the roadmap; they have not yet been written.

## The first experimental result

In R-002, all 382 input-affine equivalence classes of five-variable Boolean functions have distinct hyperplane-restriction profiles; 350 of those classes are period-free. The [C++ verification program](results/R-002-affine-reductions/affine-hyperplane-reconstruction.cpp) independently reproduces the lower-dimensional checks and uses an exhaustive coverage argument at dimension five together with the established class count. This is computational evidence for a general reconstruction question, not a proof at arbitrary dimension.

## How to read research claims

A working draft is an argument to be checked, not a peer-reviewed result. A candidate conjecture is distinct from a theorem. A lower bound or counterexample in a named oracle or restricted morphism model does not establish an unrestricted cryptographic hardness claim.

The research programme welcomes objections, corrections, alternative proofs, and concrete counterexamples. Failed approaches are valuable when they reveal exactly which assumptions or information were missing.

The companion [Combinatorial Structure of Interacting Systems](https://github.com/kjrose/combinatorial-structure-of-interacting-systems) programme follows the same research convention: formulate a structural hypothesis, test it, preserve limitations and pursue what survives.
