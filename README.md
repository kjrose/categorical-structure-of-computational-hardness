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
- **Invariants and obstructions:** find nontrivial properties preserved or monotone under specified reductions; investigate separation results and the limitations of restricted models.
- **Negative results:** record failed conjectures, counterexamples, vacuous categorical characterizations and cases where a structural invariant cannot distinguish hardness.
- **Positive results and experiments:** reproduce known benchmarks, derive restricted results, and construct reproducible small examples or counterexamples.

The long-term ambition is to develop methods capable of informing the study of cryptographic hardness conjectures. This is a research question, not a claim that any general hardness conjecture has been settled.

## Start here

- [Hash functions as morphisms](cryptographic-primitives/README.md) — the original motivation, probabilistic morphisms and security equivalence; begin here for the intuition.
- [Research roadmap](ROADMAP.md) — the initial progression of questions, from definitions and benchmarks to candidate obstruction arguments.
- [Reader's guide](READING-GUIDE.md) — a guided route through the project, to be adapted as notes appear.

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

These notes incorporate the two initial research reviews and subsequent independent checks. All are working drafts; elementary deductions, established benchmarks and computational results are distinguished from unresolved questions and claims of novelty.

| Note | Focus | Status |
| --- | --- | --- |
| [FND-001](foundations/FND-001-polynomial-time-reductions/README.md) | The category of polynomial-time reductions | Working foundation |
| [NR-001](negative-results/NR-001-computable-monotones/README.md) | Computability limitations of monotone invariants | Working draft; Rice-type argument |
| [NR-002](negative-results/NR-002-complementation-symmetry/README.md) | Complementation symmetry and categorical definability | Working draft |
| [R-001](results/R-001-products-and-decidability/README.md) | Categorical products and decidability | Working draft; unconditional necessary condition |
| [NR-003](negative-results/NR-003-security-quantifiers/README.md) | Loss of security quantifiers under categorical abstraction | Working draft; concrete-security benchmark |
| [R-002](results/R-002-affine-reductions/README.md) | Affine reduction orders and hyperplane reconstruction | Working draft; tested through five variables, with reproducible code |
| [NR-004](negative-results/NR-004-sparse-expansions/README.md) | Sparsity does not preserve generic computational hardness | Working draft; idealised oracle counterexample |

The affine laboratory currently distinguishes all 382 five-variable input-affine classes by their hyperplane-restriction profiles (350 period-free classes). This is a finite computational result, not a proof of the general reconstruction conjecture. The verification program is included with R-002.

## Research note structure

Each substantive note should explain the mathematical thought, not just the end result:

**Motivation → Hypothesis → Formalization → Proof or counterexample → Explanation of the mechanism → Surviving results → Open questions**

In particular, distinguish a theorem in a restricted model from a theorem about all efficient algorithms. State resource bounds, uniformity, distributional assumptions, and reduction direction. A categorical construction that obscures any of these distinctions is not yet adequate for a cryptographic claim.

Substantive papers should eventually include self-contained LaTeX source, a compiled PDF, and reproducible verification where applicable. Course notes are explanatory material, not claims of novelty. Existing results must be identified as benchmarks; new claims require a literature review and proof.

## Status

Active research programme; seven working notes, an initial computational result, and provisional research directions. No cryptographic hardness assumption is asserted as proved or disproved. Corrections, alternative proofs and counterexamples are welcome through GitHub issues.

Please cite individual notes and their specific revisions or tagged releases. Formal licensing is pending.
