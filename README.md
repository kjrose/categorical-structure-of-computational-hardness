# Categorical Structure of Computational Hardness

An independent mathematical research programme by Kelly J. Rose.

**Research question.** Can the structures and transformations underlying computational problems be described in a way that exposes genuine obstructions to efficient computation?

This programme brings together category theory, model theory, computational complexity and cryptography. Its motivation is not to translate an existing hardness assumption into more sophisticated notation, but to investigate whether a structural description can explain when efficient transformations are possible, when they are impossible, and what information is necessary to distinguish the two.

## Motivation

A computational problem is often studied through algorithms that solve it and reductions that relate it to other problems. What happens if we study the transformations themselves as first-class mathematical objects?

Polynomial-time reductions suggest a starting point: objects represent problems, morphisms represent appropriately defined efficient transformations, and composition represents chaining reductions. The question is whether useful invariants or obstructions survive under such transformations. Category theory provides a language for composition; model theory provides a language for definability, interpretations and expressibility. Neither, by itself, establishes a computational lower bound.

Cryptography gives this question a particularly concrete form. An efficiently computable function may be difficult to invert, even though preimages exist. A hash function can be many-to-one without being collision resistant. A trapdoor changes which transformations are available to an algorithm. The distinction between mathematical existence and efficient, uniform, probabilistic computation is fundamental.

The original motivation was a now-lost paper on hash functions as morphisms in a computationally restricted category. Probability was essential to the proposed treatment of adversaries; a central aim was to transfer security between hashes whose resource-aware diagrams matched. The [reconstructed motivating note](cryptographic-primitives/README.md) develops this intuition, gives a baseline security-equivalence proposition and explains where ordinary diagram matching fails.

## Research directions

- **Foundations:** categories of problems, algorithms and reductions; resource bounds; uniformity; relationships between different notions of reduction.
- **Model theory:** definable maps, interpretations, finite structures and logical expressibility; what can be transferred to computational complexity and under which assumptions.
- **Cryptographic primitives:** one-way functions, hash functions, trapdoor functions and security reductions, with explicit distributions, security parameters and adversary classes.
- **Resource-graded forcing and local-to-global computation:** use contextual semantics, graded execution laws and effective realization to investigate which structural properties can survive budgeted adversarial transformations.
- **Invariants and obstructions:** find nontrivial properties preserved or monotone under specified reductions; investigate separation results and the limitations of restricted models.
- **Negative results:** record failed conjectures, counterexamples, vacuous categorical characterizations and cases where a structural invariant cannot distinguish hardness.
- **Positive results and experiments:** reproduce known benchmarks, derive restricted results, and construct reproducible small examples or counterexamples.

The long-term ambition is to develop methods capable of informing the study of cryptographic hardness conjectures. This is a research question, not a claim that any general hardness conjecture has been settled.

## Start here

- [Hash functions as morphisms](cryptographic-primitives/README.md) — the original motivation, probabilistic morphisms and security equivalence; begin here for the intuition.
- [Research roadmap](ROADMAP.md) — the initial progression of questions, from definitions and benchmarks to candidate obstruction arguments.
- [Reader's guide](READING-GUIDE.md) — a guided route through the project, to be adapted as notes appear.
- **Required reading.** After [FND-001](foundations/FND-001-polynomial-time-reductions/README.md), work through [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md). Reproduce the two-colouring check, then explain why the binary swap rules out a gadget.
- [2024–2026 prior art and replication tests](references/2026-12-23-prior-art-and-replication-tests-2024-2026.md) — 26 comparisons, including what changes when a transformation must preserve witnesses, resource bounds or prover views.
- [23 December literature review](references/2026-12-23-categorical-complexity-and-proof-capabilities.md) — what polymorphisms determine, which resources a game records, and when a proof translation survives oracle access. Includes a research triage and links to exact finite checks.
- [Topos semantics and resource-aware cryptography — literature review (December 21, 2026)](references/2026-12-21-topos-resource-semantics.md) — forward citation audit, recent categorical cryptography, and new research questions.

The planned structure follows the companion programme, [Combinatorial Structure of Interacting Systems](https://github.com/kjrose/combinatorial-structure-of-interacting-systems).

| Series | Purpose |
| --- | --- |
| `foundations/` (FND) | Definitions, choices of category, and precise resource models |
| `course-notes/` (CN) | Self-contained background notes and worked examples |
| `negative-results/` (NR) | Counterexamples, limitations and failed hypotheses |
| `results/` (R) | Benchmarks, restricted theorems and constructive results |
| `conjectures/` | Explicit hypotheses, status and dependencies |
| `cryptographic-primitives/` | Case studies and security definitions |
| `model-theory/` | Interpretations and expressibility |
| `experiments/` | Reproducible computational checks |
| `references/` | Literature and research provenance |
| `research-log/` | Development history and revisions |

## Current working research notes

The December 21 and 23 reviews distinguish established results, elementary deductions, finite computations and open questions. The notes remain working drafts.

| Note | Focus | Status |
| --- | --- | --- |
| [FND-001](foundations/FND-001-polynomial-time-reductions/README.md) | The category of polynomial-time reductions | Working foundation |
| [NR-001](negative-results/NR-001-computable-monotones/README.md) | Computability limitations of monotone invariants | Working draft; Rice-type argument |
| [NR-002](negative-results/NR-002-complementation-symmetry/README.md) | Complementation symmetry and categorical definability | Working draft |
| [R-001](results/R-001-products-and-decidability/README.md) | Categorical products and decidability | Working draft; unconditional necessary condition |
| [NR-003](negative-results/NR-003-security-quantifiers/README.md) | Loss of security quantifiers under categorical abstraction | Working draft; concrete-security benchmark |
| [R-002](results/R-002-affine-reductions/README.md) | Affine reduction orders and hyperplane reconstruction | Working draft; tested through five variables, with reproducible code |
| [NR-004](negative-results/NR-004-sparse-expansions/README.md) | Sparsity does not preserve generic computational hardness | Working draft; idealised oracle counterexample |
| [CN-001](course-notes/CN-001-forcing-and-computational-semantics/README.md) | Forcing, sheaves and computational semantics | Working course note; established background |
| [FND-002](foundations/FND-002-resource-graded-security-semantics/README.md) | Resource-graded security semantics and witnessed reductions | Working foundation; elementary security transfer |
| [R-003](results/R-003-resource-graded-modalities/README.md) | Graded necessity and resource-aware composition | Working draft; deterministic benchmark |
| [NR-005](negative-results/NR-005-gluing-and-efficient-computation/README.md) | Extensional gluing does not imply efficient computation | Working draft; oracle-query benchmark |
| [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md) | What polymorphisms determine about gadget reductions | Working course note with a two-element counterexample for a broader reduction class |
| [CN-006](course-notes/CN-006-relativization-and-proof-capabilities/README.md) | Oracle access, interaction and proof translations | Working course note with an exhaustive finite test of prover information |

A useful test for an invariant is to hold its value fixed and vary the presentation. CN-005 first specifies exactly which reductions its comparison detects. CN-006 changes which participants can see the challenge. NR-003 and NR-005 ask whether taking a supremum and evaluating a section survive the loss of information.

The affine laboratory currently distinguishes all 382 five-variable input-affine classes by their hyperplane-restriction profiles (350 period-free classes). This is a finite computational result, not a proof of the general reconstruction conjecture. The verification program is included with R-002.

### New research axis: contextual security and efficient sections

Lambert’s topos account of consensus safety supplies a logical prototype for reasoning over admissible executions. FND-002 and R-003 explore a graded variant that keeps resource expenditure and the NR-003 quantifiers visible. NR-005 supplies an explicit limitation: an extensional inverse section need not have an efficient realization. The [efficient section and gluing obstruction research question](conjectures/efficient-section-obstructions/README.md) connects this with the original hash-function motivation, without presupposing a hardness lower bound. The priority literature includes [categorical UC (revised December 17, 2026)](https://arxiv.org/abs/2608.04521v2), categorical composable cryptography, task sheaves, Boolean extensive categories, and quantitative realizability. See the linked literature audit for scope and provenance.

## Research note structure

Each substantive note should explain the mathematical thought, not just the end result:

**Motivation → Hypothesis → Formalization → Proof or counterexample → Explanation of the mechanism → Surviving results → Open questions**

In particular, distinguish a theorem in a restricted model from a theorem about all efficient algorithms. State resource bounds, uniformity, distributional assumptions, and reduction direction. A categorical construction that obscures any of these distinctions is not yet adequate for a cryptographic claim.

Substantive papers should eventually include self-contained LaTeX source, a compiled PDF, and reproducible verification where applicable. Course notes are explanatory material, not claims of novelty. Existing results must be identified as benchmarks; new claims require a literature review and proof.

## Status

The programme has thirteen working notes, including three course notes, plus EXP-001 and the literature reviews. No cryptographic hardness assumption is asserted as proved or disproved. Corrections, alternative proofs and counterexamples are welcome through GitHub issues.

Please cite individual notes and their specific revisions or tagged releases. Formal licensing is pending.


## New research axis: oracle-relative capability collapse

The programme now treats access to computational capabilities as an explicit index of categories of problems and transformations. The motivation is precisely the contrasting oracle worlds in Baker–Gill–Solovay, and the additional proof power obtained by bounded randomized interaction in Arthur–Merlin systems. Trusted oracle access and interaction with an untrusted prover are different mechanisms.

- [Literature review: categorical UC, oracle-relative computation and interactive proofs](references/2026-12-21-categorical-uc-and-oracle-relativity.md) — detailed comparison of Farshim et al. (December 17, 2026 revision), Broadbent–Karvonen, constructive cryptography, oracle relativization, interactive proofs, and relative realizability.
- [Research question: oracle-relative capability collapse](conjectures/oracle-relative-capability-collapse/README.md) — a precise elementary calibration: a nontrivial language L is in P^O iff it is isomorphic to the easy decision language {1} in the **thin** oracle polynomial-time reduction category. The loop exists for every nontrivial NP^O language in a collapsing world, and a required arrow fails in a separating world. Mutual reductions are not necessarily actual inverse functions. The class-collapse characterization is a restatement of known complexity phenomena, not a new lower bound.
- [Roadmap §7](ROADMAP.md#7-oracle-relative-capability-collapse-and-composable-computational-power-new-theoretical-priority) — capability transport, proof translations, structural obstructions and resource-sensitive security. Planned R-004, NR-006, R-005, FND-005 and background notes; all are research targets, not established new results.

The aim is to understand which structural constraints preserve efficient realizability, where explicit capabilities remove an obstruction, and which quantitative witnesses transfer between ordinary reductions, proof systems and cryptographic primitives. We retain existing research tracks and the distinction between extensional mathematical existence and efficient uniform computation.


### First oracle laboratory experiment

[**EXP-001 — Linear oracle capability lattice**](experiments/EXP-001-linear-oracle-capabilities/README.md) is now available as a reproducible working benchmark. It exhaustively verifies 4,096 capability regimes across five query budgets (20,480 comparisons between a linear-algebra solver and an independent adaptive decision-tree solver), confirms the counts analytically, and records all generated data and tests. Even equal-size full-rank bases can have different target-realization costs: the example generalizes to a 3-versus-n query separation. This is a restricted oracle-query result and a calibration of the resource-sensitive programme, not a new general hardness theorem.
