# Research question — Efficient section and gluing obstructions

**Status:** Open research direction, 2026-12-21. NOT an established conjecture or theorem; the precise hypothesis is to be selected after benchmarking and literature comparison.

## Motivation

The original programme sought security equivalences between algebraically distinct cryptographic primitives using diagrams of computationally restricted morphisms. Lambert's forcing semantics suggests context-sensitive properties; task sheaves in distributed computing suggest obstructions to coherent solutions. In cryptography, however, the solution can exist mathematically even when practically every admissible adversary fails to compute it. NR-005 isolates this difference.

## Candidate formalization

Let (C,J) be a suitably specified site of computational contexts, and F a sheaf or presheaf of candidate solution data, with a chosen effective representation of its fibres and structure maps. For each parameter n, sample challenges x from the game distribution. A solution datum includes a witness that can be checked in the specified experiment. A compatible global or local section of F represents an extensional strategy on the relevant contexts. A grade b specifies a uniform machine description bound, polynomial clock, oracle access and other relevant resources as in FND-002. Introduce a relation Real_b(s) meaning that the section s admits a grade-b uniform realization with stated correctness or advantage under the sampled challenges.

This is not yet a definition of an effective topos: site, representation, maps, challenge distributions, and the semantics of uniform realizability all require precise choices. There may be multiple incompatible realizations and local choices of witnesses cannot automatically be glued into a globally coherent *efficient* program. Define what "global" means (object of the site or global section of F) separately in each model.

## Research questions

1. **Soundness and adequacy:** can we express existence of a uniform admissible inversion or distinguishing algorithm as existence of an appropriately realized section, and prove both directions without an implicit choice of nonuniform advice?
2. **Nontrivial obstruction:** does there exist a structural invariant of the effective site or graded section data that is necessary for efficient realizability and can be bounded independently of the optimum adversarial advantage? Encoding cost directly into a definition and restating the hardness assumption would be circular.
3. **Transfer:** can precisely specified resource-respecting maps preserve or bound the obstruction, and induce sound security reductions in the sense of FND-002? Which data must the maps retain?
4. **Lambert's prospectus:** can the covariant forcing construction be modelled using an opposite-category site, cosheafification, or an appropriate Isbell-style duality without assuming unrealistic estimator surjectivity? Prove the topology axioms, specify variance, and compare the resulting forcing to §8 before claiming equivalence.
5. **Resource-aware covers:** can a coverage model respect composition of bounded execution costs (R-003) and the external quantification over fixed resource grades (NR-003)? Ordinary Grothendieck coverage and a fixed budget need not be closed under the same operations.
6. **Probabilistic strategies:** can distributions, distinguishers, and simulator existence enter the construction while preserving adaptive strategy composition and advantage loss? Compare categorical UC, bounded linear logic, quantitative realizability, and resource theories.

## Modal existence and uniform access

**Established theorem from literature.** Danel Ahman and Andrej Bauer, [Sheaves as Oracle Computations](https://doi.org/10.4230/LIPIcs.FSCD.2026.1), Theorems 4.20–4.22, already give a comparison between equifoliate oracle trees and sheafification. Their map preserves the represented value. Surjectivity is modal. Moving the existence of a representing tree outside that modality or requiring one algorithm to produce a tree of bounded size for every input is an additional step. The set-cover evaluator in NR-005 assumes the selector and a uniform local evaluator explicitly.

**Elementary deduction in the external finite model only.** A leaf labelled a and a binary query with both leaves labelled a return the same value for every response. As presented, their worst-case depths are zero and one. The constant output admits a zero-query realization in both cases. This distinguishes the cost of a given representative from the optimum for the value. It gives no lower bound on the latter.

**Proposed experiment.** Fix a finite, explicitly encoded family of legal views. Give each input a nonempty list of permitted representatives, each with an evaluation cost. First test whether one can choose within budget on each list. Then require that choices commute with the specified relabellings. A symmetry of an input must fix its chosen representative. Two tied representatives exchanged by that symmetry already separate pointwise existence from an equivariant choice. Finally specify what index is available to a uniform selector and charge its construction. An absence of equivariant choice does not rule out an efficient algorithm using a fixed ordering. Compare [items 09 and 11 of the prior-art review](../../references/2026-12-23-prior-art-and-replication-tests-2024-2026.md).

## A test with genuine overlaps

**Established theorem from literature.** [Abramsky, Propositions 5.1–5.2](https://arxiv.org/abs/2206.12156) relates global sections to homomorphisms for k at least the maximum relation arity. Use the following elementary version with explicitly listed local assignments.

**Elementary deduction.** Cover a graph by edges and singletons. On each edge choose a proper two-colouring, requiring equal colours on shared vertices. A three-vertex path has two compatible choices. A triangle has none, since two successive flips force the endpoints of the third edge to agree. Both have two local colourings on every edge. Local nonemptiness, existence of compatible data and access to such data are three distinct tests.

For an evaluation problem, supply a compatible family and uniform access to an incident piece for each vertex, with a singleton for isolated vertices. [NR-005](../../negative-results/NR-005-gluing-and-efficient-computation/README.md) then bounds the cost of returning the assigned colour. If only the graph is given, producing the family remains a separate obligation. This is a set-cover example. It assumes no site of distributed runs.

**Proposed experiment.** For paths and cycles with explicit vertex and edge lists, enumerate compatible edge families and global colourings independently. Compare counts and restriction maps. Then measure the number of local reads needed to evaluate a supplied section when an incidence index is present or absent. Fix the input ordering and charge index construction separately. For a distributed analogue, first identify the execution cut and causal restrictions of [Felber, Hummes Flores and Rincon Galeana, Theorem 20](https://arxiv.org/abs/2503.02556).

## Required benchmarks and falsification tests

- An identity or explicitly efficiently invertible bijection: no obstruction to the obvious realization.
- A uniformly random permutation with forward-only oracle access: a unique extensional inverse, but average query hardness from NR-005. Any candidate distinguishing the oracle-access cases must be shown to depend on the stated access model.
- The same permutation with inverse-oracle access: the obstruction should vanish or change appropriately, despite unchanged extensional graph.
- A resource-grade path of length two (R-003): detect the loss of fixed-budget transitivity.
- A finite-exception family of adversaries (NR-003): reject pointwise suprema over all PPT algorithms or grades.
- A genuinely solvable distributed task and a task with a known obstruction: reproduce a meaningful local-to-global example from Felber, Hummes Flores and Rincon Galeana before generalizing.
- An affine finite-function benchmark (R-002): assess whether any invariant captures something beyond the already-computed restriction profiles.

## Surviving results and criteria for a paper

Current elementary results establish only that graded execution operators obey particular composition laws and ordinary existence of sections does not imply efficient realizability. The oracle theorem is restricted to a forward-query model and averaged random oracle. Neither result solves P vs NP, proves an explicit one-way function, or provides a separation in unrestricted computation.

A publishable next result should state a specific model; prove a soundness theorem for a candidate invariant or obstruction; and exhibit at least one nontrivial, independently checkable example in which it distinguishes attainable resource costs. If no candidate works, record the failed hypothesis and a counterexample instead.

## Dependencies and reading

[CN-001](../../course-notes/CN-001-forcing-and-computational-semantics/), [FND-002](../../foundations/FND-002-resource-graded-security-semantics/), [R-003](../../results/R-003-resource-graded-modalities/), [NR-005](../../negative-results/NR-005-gluing-and-efficient-computation/), [literature audit](../../references/2026-12-21-topos-resource-semantics.md).
