# Categorical Structure of Computational Hardness

An independent mathematical research programme by Kelly J. Rose.

**Research question.** Can the structures and transformations underlying computational problems be described in a way that exposes genuine obstructions to efficient computation?

This programme brings together category theory, model theory, computational complexity and cryptography. Its motivation is not to translate an existing hardness assumption into more sophisticated notation, but to investigate whether a structural description can explain when efficient transformations are possible, when they are impossible, and what information is necessary to distinguish the two.

## Motivation

A computational problem is often studied through algorithms that solve it and reductions that relate it to other problems. What happens if we study the transformations themselves as first-class mathematical objects?

Polynomial-time reductions suggest a starting point: objects represent problems, morphisms represent appropriately defined efficient transformations, and composition represents chaining reductions. The question is whether useful invariants or obstructions survive under such transformations. Category theory provides a language for composition; model theory provides a language for definability, interpretations and expressibility. Neither, by itself, establishes a computational lower bound.

Cryptography gives this question a particularly concrete form. An efficiently computable function may be difficult to invert, even though preimages exist. A hash function can be many-to-one without being collision resistant. A trapdoor changes which transformations are available to an algorithm. The distinction between mathematical existence and efficient, uniform, probabilistic computation is fundamental.

## Research directions

- **Foundations:** categories of problems, algorithms and reductions; resource bounds; uniformity; relationships between different notions of reduction.
- **Model theory:** definable maps, interpretations, finite structures and logical expressibility; what can be transferred to computational complexity and under which assumptions.
- **Cryptographic primitives:** one-way functions, hash functions, trapdoor functions and security reductions, with explicit distributions, security parameters and adversary classes.
- **Invariants and obstructions:** find nontrivial properties preserved or monotone under specified reductions; investigate separation results and the limitations of restricted models.
- **Negative results:** record failed conjectures, counterexamples, vacuous categorical characterizations and cases where a structural invariant cannot distinguish hardness.
- **Positive results and experiments:** reproduce known benchmarks, derive restricted results, and construct reproducible small examples or counterexamples.

The long-term ambition is to develop methods capable of informing the study of cryptographic hardness conjectures. This is a research question, not a claim that any general hardness conjecture has been settled.

## Start here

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

## Research note structure

Each substantive note should explain the mathematical thought, not just the end result:

**Motivation → Hypothesis → Formalization → Proof or counterexample → Explanation of the mechanism → Surviving results → Open questions**

In particular, distinguish a theorem in a restricted model from a theorem about all efficient algorithms. State resource bounds, uniformity, distributional assumptions, and reduction direction. A categorical construction that obscures any of these distinctions is not yet adequate for a cryptographic claim.

Substantive papers should eventually include self-contained LaTeX source, a compiled PDF, and reproducible verification where applicable. Course notes are explanatory material, not claims of novelty. Existing results must be identified as benchmarks; new claims require a literature review and proof.

## Status

Founding prospectus; research directions are provisional. No cryptographic hardness assumption is asserted as proved or disproved. Corrections, alternative proofs and counterexamples are welcome through GitHub issues.

Please cite individual notes and their specific revisions or tagged releases. Formal licensing is pending.
