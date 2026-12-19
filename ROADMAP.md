# Research Roadmap

Status: founding prospectus, 2026-12-19. The items below are proposed notes and questions, not established new results.

## Programme I — What is a computational transformation?

**FND-001 (planned): Problems and resource-bounded morphisms.**

Start with decision languages over a fixed alphabet and morphisms given by polynomial-time many-one reductions: a map f from A to B must satisfy x in A iff f(x) in B. Identity and composition give the elementary categorical model. Compare the resulting reachability preorder with richer categories that retain the reductions themselves.

Next consider search and promise problems, randomized reductions, oracle reductions, circuits and families indexed by input length or security parameter. Specify domains, representations, uniformity, composition and resource bookkeeping in every case.

**CN-001 (planned): Reductions, categories and preorders.** Definitions, worked examples, morphism direction, universal properties, and the difference between a category and its reachability preorder.

**NR-001 (candidate): Forgetting too much.** Examine whether passing to the reachability preorder or quotienting by mutual reducibility removes precisely the information needed to distinguish algorithmic or cryptographic behaviour. This is a proposed negative-result note, not a priority claim.

## Programme II — What does one-wayness mean structurally?

**FND-002 (planned): Efficient maps and inversion.**

Compare a category of all relevant maps with resource-bounded subcategories. For a family of efficiently computable bijections, an inverse exists mathematically; the question is whether it is available in a specified computational model. For non-injective functions, inversion must be formulated as finding a preimage, not as a two-sided categorical inverse.

Worst-case invertibility is not the same as cryptographic one-wayness. Introduce security parameters, sampling distributions, uniform/nonuniform adversaries, negligible probabilities, and randomized algorithms before making a cryptographic claim.

**CN-002 (planned): Average-case hardness and security games.** Distinguish preimage, second-preimage and collision resistance; distinguish one-way functions from one-way permutations.

**NR-002 (candidate): Non-invertibility is not one-wayness.** Use elementary many-to-one maps with efficient preimage and collision algorithms as a sanity check against purely algebraic or categorical characterizations. Determine what extra structure a security-aware formulation requires.

## Programme III — Definability and expressive power

**FND-003 (planned): Interpretations and computational reductions.**

Study finite structures, encodings, definable interpretations, and the relation between logical expressibility and efficient transformations. Compare first-order interpretations, extensions of the logic, and general polynomial-time reductions. State exactly which structure and ordering assumptions are available.

**CN-003 (planned): Finite model theory and descriptive complexity.** Review relevant capture and separation results, with hypotheses and examples.

**NR-003 (candidate): Restricted maps versus unrestricted algorithms.** If a problem has no reduction of a certain definable form, what is actually ruled out? Identify counterexamples to unjustified transfers from restricted morphism classes to general polynomial-time algorithms.

## Programme IV — Invariants, obstructions and transport

**Q-001:** Is there an effectively computable invariant of problems that is nontrivial and monotone under a specified resource-bounded morphism class?

A candidate monotone I with A → B implying I(A) ≤ I(B) could obstruct a reduction A → B by exhibiting I(A) > I(B). The burden is proving monotonicity for the full stated class, showing nontriviality, and identifying the exact consequence of absence of a reduction. A monotone restricted to a subclass of morphisms does not automatically imply an unrestricted lower bound.

**Q-002:** Can additional structure on algorithms or reductions retain quantitative information lost by the mere existence of morphisms?

**Q-003:** Can logical interpretations or definable invariants be transported between categories in a way that preserves meaningful resource bounds?

**Q-004:** Can a categorical formulation of security distinguish worst-case inversion, average-case inversion, collision finding, and adversarial composition without simply restating each original security definition?

These are research questions, not formal conjectures. Promote an item to the conjecture index only after definitions, quantifiers, assumptions and plausible tests have been specified.

## Programme V — Cryptographic case studies

Begin with toy finite examples for counterexamples and pedagogical checks, then parameterized families. Classical case studies may include one-way functions, hash families, trapdoor permutations, discrete logarithm, factoring and lattice-based assumptions, with appropriate distinction between decision, search, worst-case, average-case and security-game formulations.

For each primitive:

1. State the mathematical construction separately from its security assumption.
2. Identify known reductions and their exact direction, overhead, probabilities and adversary models.
3. Identify the categorical and model-theoretic structure that might matter.
4. Test candidate invariants against easy examples and known equivalences.
5. If a separation is obtained, state the restricted model and whether it has consequences for a standard assumption.

No attack or general hardness result is presumed.

## Literature and barriers

Before claiming novelty, compare the programme with categorical complexity, categorical cryptographic security and composability, finite model theory/descriptive complexity, proof complexity, algebraic complexity, structural complexity and existing lower-bound methods.

Explicitly test whether proposed unrestricted lower-bound arguments encounter relativization, natural-proofs or algebrization barriers where applicable. Do not invoke a barrier without specifying its hypothesis and how the argument fits it.

## Research conventions

Use the same structure as the companion research repository: motivation, hypothesis, formalization, proof or counterexample, explanation of the mechanism, surviving results, open questions. Record discarded approaches and why they failed. Benchmark established results before attempting new results. Mark all unreviewed notes as working drafts.

A small precise theorem or counterexample is a better first contribution than a sweeping conjecture with no clear test.
