# Reader's Guide

This is the entry point for an active, developing mathematical research programme. Each numbered note is a working draft. Start with the [README](README.md) for the motivation, then choose a route through the actual mathematics.

## The central question

When can structure-preserving transformations tell us something substantive about computational hardness? Category theory describes composition and obstructions; model theory describes definability and interpretations; cryptography supplies the challenge of quantifying efficient adversaries correctly.

The programme starts with calibration and negative results, rather than claiming a new lower-bound method. The [roadmap](ROADMAP.md) distinguishes existing notes, open questions and planned background material.

## Core reading path

**Start here for the original intuition:** [Hash functions as morphisms](cryptographic-primitives/README.md). The lost paper's motivating ideas are reconstructed here: efficient probabilistic morphisms, the distinction between three hash security games, equivalence via matching resource-aware diagrams, and a conditional counterexample showing why ordinary categorical isomorphism is too weak. Then proceed to the numbered foundational notes below.

1. **[FND-001 — The category of polynomial-time reductions](foundations/FND-001-polynomial-time-reductions/README.md).** Define the objects and arrows, then see what the reachability preorder forgets.
2. **Required reading · [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md) — What the polymorphism functor determines.** Work through the gadget criterion and the involution example before the negative results. Which direction of the equivalence survives if we allow every log-space reduction? Reproduce the binary table check and identify the step that uses naturality.
3. **[NR-001 — Computability limitations of monotone invariants](negative-results/NR-001-computable-monotones/README.md).** Understand degree collapse and the Rice-type argument, including what these do not rule out.
4. **[NR-002 — Complementation symmetry](negative-results/NR-002-complementation-symmetry/README.md).** See why acceptance polarity matters and why witness structure is a promising extension.
5. **[R-001 — Categorical products and decidability](results/R-001-products-and-decidability/README.md).** A concrete structural theorem: existence of a categorical self-product forces decidability.
6. **[R-002 — Affine reduction orders and hyperplane reconstruction](results/R-002-affine-reductions/README.md).** A deliberately restricted laboratory with exact finite invariants, explicit counterexamples, and a reproducible computation. Read this if you want to see the programme work on a tractable mathematical problem.
7. **[NR-003 — Loss of security quantifiers](negative-results/NR-003-security-quantifiers/README.md).** Cryptographic security is not a pointwise maximum over all polynomial-time algorithms.
8. **[NR-004 — Sparsity and generic computational hardness](negative-results/NR-004-sparse-expansions/README.md).** The expansion of a mathematical structure can expose concentrated information even when the added relation is sparse.

The first five notes form the foundational narrative. The next three can be read independently with the baseline definitions. The following track extends the resource-security work after the December 2026 literature review.

9. **[CN-001 — Forcing, sheaves and computational semantics](course-notes/CN-001-forcing-and-computational-semantics/README.md).** Background detour: learn why truth at a state and truth under all continuations differ, and how variance and gluing work.
10. **[FND-002 — Resource-graded security semantics](foundations/FND-002-resource-graded-security-semantics/README.md).** Carry explicit resource and advantage-loss grades through security reductions; read NR-003 first.
11. **[R-003 — Resource-graded modalities](results/R-003-resource-graded-modalities/README.md).** An elementary benchmark: fixed-budget persistence fails, and composition needs resource addition.
12. **[NR-005 — Gluing does not imply efficient computation](negative-results/NR-005-gluing-and-efficient-computation/README.md).** The important distinction between existence of a section and computational access to it, with a random-permutation query benchmark.
13. **[Efficient section and gluing obstructions](conjectures/efficient-section-obstructions/README.md).** Open research questions and falsification tests.

## Specialist routes

| Background or interest | Suggested route |
| --- | --- |
| Category theory | FND-001 → CN-005 → NR-002 → R-001 → NR-001 |
| Complexity and computability | FND-001 → CN-005 → NR-001 → NR-002 → R-001 |
| Combinatorics and finite algebra | CN-005 → R-002, then NR-001 for the contrast with unrestricted reductions |
| Cryptography | [Hash functions as morphisms](cryptographic-primitives/README.md) → NR-003 → FND-002 → R-003 → NR-005; NR-004 and R-002 for oracle and finite-algebra benchmarks; FND-001 for reductions |
| Model theory and logic | CN-005 → NR-002 → CN-001 → Lambert → R-003 → NR-005; NR-004 and the model-theoretic roadmap |
| Topos theory / local-to-global problems | CN-001 → Lambert §§3, 8, 10 → FND-002 → R-003 → NR-005 → efficient section/gluing questions |

Read [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md) after FND-001 on every route. Use [CN-006](course-notes/CN-006-relativization-and-proof-capabilities/README.md) for the change from trusted queries to interactive proofs. CN-002 to CN-004 and CN-007 to CN-008 remain planned. See the [roadmap](ROADMAP.md) for their scope.

## Literature-led research detour (December 2026)

Start with the [23 December literature review](references/2026-12-23-categorical-complexity-and-proof-capabilities.md) for the precise theorem statements and limitations. For each new claim, name the objects, the admissible arrows, the resource bound and the uniformity convention. Use the two examples in CN-005 to test both directions of any proposed equivalence.

Read the [literature and citation audit](references/2026-12-21-topos-resource-semantics.md). Begin with [Lambert (2021)](https://arxiv.org/abs/2111.07461), then the recent [categorical UC paper](https://arxiv.org/abs/2608.04521v2) (revised December 17, 2026), and [Broadbent–Karvonen](https://arxiv.org/abs/2208.13232). For a nontrivial local-to-global benchmark read the 2025 [task sheaf paper](https://arxiv.org/abs/2503.02556). The audit identifies one indexed direct citing preprint, [Hernández–Sánchez-Soto (2026)](https://arxiv.org/abs/2606.19519), and explains why its proposed sheafification is not yet a demonstrated algorithmic realization. The graded extension is a working direction, not an established complexity separation.

## The first experimental result

In R-002, all 382 input-affine equivalence classes of five-variable Boolean functions have distinct hyperplane-restriction profiles; 350 of those classes are period-free. The [C++ verification program](results/R-002-affine-reductions/affine-hyperplane-reconstruction.cpp) independently reproduces the lower-dimensional checks and uses an exhaustive coverage argument at dimension five together with the established class count. This is computational evidence for a general reconstruction question, not a proof at arbitrary dimension.

## How to read research claims

A working draft is an argument to be checked, not a peer-reviewed result. A candidate conjecture is distinct from a theorem. A lower bound or counterexample in a named oracle or restricted morphism model does not establish an unrestricted cryptographic hardness claim.

The research programme welcomes objections, corrections, alternative proofs, and concrete counterexamples. Failed approaches are valuable when they reveal exactly which assumptions or information were missing.

The companion [Combinatorial Structure of Interacting Systems](https://github.com/kjrose/combinatorial-structure-of-interacting-systems) programme follows the same research convention: formulate a structural hypothesis, test it, preserve limitations and pursue what survives.


## Specialist route: capability-relative complexity and categorical cryptography

For readers interested in whether computational power can change the availability of morphisms, and whether that change produces measurable cryptographic equivalences:

1. Start with [FND-001](foundations/FND-001-polynomial-time-reductions/README.md), especially the distinction between actual reductions and mutual reducibility. Read [NR-001](negative-results/NR-001-computable-monotones/README.md) and [NR-002](negative-results/NR-002-complementation-symmetry/README.md) for limitations of bare categorical invariants.
2. Read [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md) and [CN-006](course-notes/CN-006-relativization-and-proof-capabilities/README.md). Identify what changes when a prover learns a hidden challenge. Read the [oracle-relative capability-collapse research question](conjectures/oracle-relative-capability-collapse/README.md). The elementary loop benchmark gives a precise interpretation of collapsing and separating oracle worlds without asserting any new separation. Follow the literature links for Baker–Gill–Solovay, Babai–Moran, Shamir and Van Oosten; distinguish trusted oracle responses from untrusted prover strategies.
3. Read [FND-002](foundations/FND-002-resource-graded-security-semantics/README.md), [NR-003](negative-results/NR-003-security-quantifiers/README.md), [R-003](results/R-003-resource-graded-modalities/README.md), and [NR-005](negative-results/NR-005-gluing-and-efficient-computation/README.md). These establish the need for explicit uniformity, resource bounds and realization witnesses. [NR-004](negative-results/NR-004-sparse-expansions/README.md) warns that seemingly minor added oracle relations may hide significant information.
4. Read the [detailed categorical UC and oracle-relativity literature review](references/2026-12-21-categorical-uc-and-oracle-relativity.md), then Farshim et al. v2 (especially §§III, V and Appendix A), Broadbent–Karvonen §§4–5 and the concrete runtime/composability literature. Distinguish UC secure emulations from game-reduction witnesses.
5. Follow the [new roadmap track](ROADMAP.md#7-oracle-relative-capability-collapse-and-composable-computational-power-new-theoretical-priority) for planned R-004, NR-006, R-005, FND-005, CN-006 and CN-009. These are planned review drafts, not established results.

The long-term test is whether an independently motivated computational invariant or explicit translation predicts the existence or absence of a required morphism, rather than simply restating a hardness claim. A classical class collapse is a calibration example, not a new proof; the richer witnessed category must retain the resource cost of the corresponding transformations.
