# What survives a change of presentation?

**Literature and integration review · 23 December 2026**

Base revision [81ac266](https://github.com/kjrose/categorical-structure-of-computational-hardness/commit/81ac26683e3a3f82fbe5d1488c8023175b2b9b8d). Companion notes [CN-005](../course-notes/CN-005-csp-and-promise-csp/README.md) and [CN-006](../course-notes/CN-006-relativization-and-proof-capabilities/README.md). The December 21 [topos](2026-12-21-topos-resource-semantics.md) and [UC and oracle](2026-12-21-categorical-uc-and-oracle-relativity.md) reviews remain historical records.

**Decision.** Adopt one positive control and two contrasting oracle tests. The CSP invariant characterizes existence of a specified kind of reduction. Its converse fails for general log-space reductions, even on the small templates in CN-005. For interactive proofs, one must specify what each participant can see before asking which strategies exist. Count resources *within* those rules.

## Reading and evidence

This is a targeted review of work encountered in September–December, including earlier foundations. The labels below classify relevance to this repository. Results attributed to papers are **established theorem from literature** in the sense of a stated result of the cited source. Preprints remain preprints. We checked statements and proof dependencies, without independently refereeing every proof. Local arguments carry separate labels. A question is a proposed check, with no priority claim.

The scope is finite model theory, reductions, proof translations, observation and compositional security definitions. No assessment of a particular primitive or of the hardness of its underlying problem is made. The generic-group question in NR-004 is outside this review.

### How to audit a proposed invariant

**Elementary deduction.** Fix encoded presentations P, a specified class G of promise-preserving maps, and a larger resource-bounded class L containing G. Write I(P) for a contravariant invariant, using only existence of comparison arrows. Separate three obligations.

1. A comparison I(Q) → I(P) yields a G-reduction P → Q. Exhibit an instance map and check both promise sides. Distinguish a map for each pair of fixed templates from a uniform compiler given template descriptions.
2. Every G-reduction induces such a comparison. This establishes an exact test for existence in G. It says nothing about multiplicity of witnesses or how to decide whether the comparison exists.
3. Prove the inclusion G ⊆ L for the chosen encoding. To replace G by L in the equivalence one still needs the reverse implication from **every L-reducible pair** to a comparison.

The first two conditions identify the preorder of G-reductions with the reversed comparison preorder on the image after quotienting both by mutual reachability. Indeed each implication transfers one inequality, so two-way reachability transfers and reflects. No effective recognition procedure follows. “Complete” must name the preorder.

## I. Finite templates and maps

**BENCHMARK / POSITIVE CONTROL** · Maximilian Hadek, Tomáš Jakl and Jakub Opršal, [A Categorical Perspective on Constraint Satisfaction: The Wonderland of Adjunctions](https://doi.org/10.4230/LIPIcs.LICS.2026.54), LICS 2026, LIPIcs 380, 54:1–27. [Full v3](https://arxiv.org/abs/2503.10353v3), including Appendix A. Use the proceedings DOI ending in 54 despite the earlier 22 in v3.

* Definitions 3.1 and 3.3 and Theorem 3.8 connect homomorphisms and diagram solutions for finite copresheaves. Lemma 4.3 identifies the functor of polymorphisms with a right Kan extension. Theorem 4.1 gives sufficiency for log-space reduction. The reverse map in Theorem 4.5 has a log-space guarantee when the input sets have bounded size.
* Definition 5.10, Lemma 5.11, Proposition 5.12 and Theorem 5.1 give the exact **gadget** criterion. Lemma 5.15 uses finite products. Proposition 5.17 reconciles the two constructions. Appendix A.5–A.8 explains why retaining witnesses changes a weak homomorphism correspondence into a hom-set bijection. For ordinary CSP, Theorem 1.3 states the Bulatov–Zhuk dichotomy in these terms. A natural map Ran_A A → Id on finite sets gives NP-completeness, and its absence gives membership in P. For PCSP, Corollary 4.8 takes Ran_A B → Id as a sufficient condition for NP-completeness via a log-space reduction from 3-colouring. No converse for general PCSP follows.
* FND-001, NR-001/002, CN-005 and planned FND-003. The invariant, its categorical derivation and the restricted equivalence are prior art. Unlike an arbitrary verifier index, a fixed diagram supplies finite sorts, a polarity and a realizable instance translation. Can we exhibit the failure of obligation 3's converse without a complexity assumption? CN-005 does so and separately checks the empty-sort edge case of §6.

**DIRECT PRIOR ART** · Libor Barto, Jakub Bulín, Andrei Krokhin and Jakub Opršal, [Algebraic Approach to Promise Constraint Satisfaction](https://doi.org/10.1145/3457606), JACM 68(4), 28 (2021), [full text](https://arxiv.org/abs/1811.00970), Theorems 3.1, 3.12 and 4.12. Minion homomorphisms give reductions in the reverse direction and correspond to pp-constructibility for the relational templates. This predates the Kan presentation. CN-005 should ask which minor maps a proposed summary preserves. Counting operations alone omits their action under substitution.

**STRONG SUPPORTING LITERATURE** · Andrei Krokhin, Jakub Opršal, Marcin Wrochna and Stanislav Živný, [Topology and Adjunction in Promise Constraint Satisfaction](https://doi.org/10.1137/20M1378223), SIAM J. Comput. 52 (2023), 38–79, [preprint](https://arxiv.org/abs/2003.11351) Theorem 4.6. The two template maps characterize validity for the given digraph adjunction in the existence sense. Runtime needs a separate argument. FND-001 and CN-005 inherit that warning. Does forgetting parallel witnesses preserve a bijection or only existence?

**STRONG SUPPORTING LITERATURE** · Libor Barto, Maximilian Hadek and Dmitriy Zhuk, [Toward a Uniform Algorithm and Uniform Reduction for Constraint Problems](https://arxiv.org/abs/2604.06335), preprint (2026), Theorems 6.6 and 6.11. For their minion R, success of the R-relaxation on a template is equivalent to R → Pol(A,B). This already answers a restricted question about transferring the power of a relaxation. It gives no cost guarantee for an arbitrary functor. CN-005 and FND-003 should specify a relaxation before measuring transfer. Can success of the chosen level be tested separately from the cost of running it?

**DIRECT PRIOR ART** · Baptiste Chanus and Damiano Mazza, [A Categorical Approach to Describing Complexity Classes](https://www-lipn.univ-paris13.fr/~mazza/papers/BoolLext.pdf), manuscript, 26 January 2024, §3, Theorems 22, 25, 26 and 28. Their distinct specifications over Str describe NP, P, coNL and P/poly. The extra syntax matters for NR-002. Class descriptions in enriched settings are established. Which data or logical operations would an automorphism of bare Red have to preserve to act on these specifications?

**STRONG SUPPORTING LITERATURE** · Saugata Basu and M. Umut Isik, [Categorical Complexity](https://doi.org/10.1017/fms.2020.26), Forum Math. Sigma 8 (2020), e34, [preprint](https://arxiv.org/abs/1610.07737) Definitions 3.13 and 6.3–6.5. Diagram construction costs and functor growth already exist. They depend on generators and operations. R-001's self-product condition and R-002's finite affine decks supply neither such a presentation nor a uniform machine simulation. Does a proposed cost count construction of a diagram or evaluation of one of its maps?

## II. Which resource does the category record?

**DIRECT PRIOR ART** · Marco Gaboardi, Shin-ya Katsumata, Dominic Orchard and Tetsuya Sato, [Graded Hoare Logic and its Categorical Semantics](https://doi.org/10.1007/978-3-030-72019-3_9), ESOP 2021, pp. 234–263, Definition 1 and Example 5. Their ordered monoid indexes hom-sets with weakening and graded composition. FND-002's deterministic sublevel sets are a special case, with inclusions for weakening. Even this general definition has antecedents cited there. A grade need not be a minimum cost. Does converting an arbitrary graded hom-family back to sublevel sets lose distinct witnesses?

**DIRECT PRIOR ART** · Samson Abramsky and Luca Reggio, [Arboreal Categories: An Axiomatic Theory of Resources](https://arxiv.org/abs/2102.08109), LMCS 19(3), 14 (2023), Definitions 5.3, 7.1 and 7.8, Theorem 7.16. A family of comonadic adjunctions presents bounded observations through paths. This already covers indexing by a logical resource. The index need not be consumed by sequential execution. For R-003, what extra map would implement budget splitting?

**DIRECT PRIOR ART** · Samson Abramsky, Anuj Dawar and Pengming Wang, [The Pebbling Comonad in Finite Model Theory](https://arxiv.org/abs/1704.05124), LICS 2017, preprint Theorems 4 and 23. The pebble index counts reusable pebbles. For finite nonempty structures the least coalgebra index is Gaifman treewidth plus one. This parameter is known. Reuse permits arbitrarily long plays. Could EXP-001 use the same index? Only after giving a play translation that respects its total query cap. The present model has none.

**STRONG SUPPORTING LITERATURE** · Tomáš Jakl, [Categorical Finite Model Theory: Game Comonads and Arboreal Categories](https://tomas.jakl.one/posts/habilitation), [habilitation manuscript](https://kam.mff.cuni.cz/~jaklt/files/habilitation.pdf), 23 September 2026. §§2.3–2.6, Theorem 2.4.2 and Proposition 2.5.4 separate strategy maps from coalgebras. Theorem 6.8.7 reconstructs the Ehrenfeucht–Fraïssé comonad as the density comonad of a particular primitive-positive interpretation. This is genuine syntax-to-semantics prior art for FND-003. It does not translate arbitrary interactive proofs. Can a proposed interpretation name its syntax, comparison maps and resource before invoking density?

**BENCHMARK / POSITIVE CONTROL** · Samson Abramsky, Thomas Laure and Luca Reggio, [Existential and positive games: a comonadic and axiomatic view](https://doi.org/10.1016/j.apal.2026.103775), Ann. Pure Appl. Logic 177(9), 103775 (2026). Numbering from [v2](https://arxiv.org/abs/2503.01247v2). Theorems 3.6, 4.1 and 5.3 separate three directional preservation tests on cofree objects.

| Fragment | Test | Information retained |
| --- | --- | --- |
| Existential positive | Morphism | Preservation of positive atomic data |
| Existential, allowing negation | Pathwise embedding | Reflection along individual plays |
| Positive, allowing universal quantifiers | Positive bisimulation | Back and forth with a directed comparison |

Use their equality expansion for the indicated first-order and finite-variable cases. Their variable-bounded logic allows infinitary connectives. Definition 5.1 permits a bijective middle morphism whose inverse need not preserve relations. Theorem 7.2 treats existential games abstractly. Theorem 8.6 for positive games assumes a faithful path functor, colimits of tree-indexed path diagrams, tree-connected paths and a product of the compared objects. These are logical preservation theorems. For CN-001 and R-003, would the morphism chosen for a claim actually reflect atomic information? No novelty attaches to these tests.

**DIRECT PRIOR ART** · Tomáš Jakl, Dan Marsden and Nihil Shah, [A categorical account of composition methods in logic](https://arxiv.org/abs/2405.06664), LMCS 21(4), 10 (2025), Theorems 3.2, 4.5 and 5.17. Component comparison maps suffice for the positive existential implication, Kleisli laws support counting equivalences, and additional conditions enter preservation of open pathwise embeddings. FND-003 and R-003 should ask which coherence equations a comparison satisfies. One cannot infer a law from pointwise existence.

**STRONG SUPPORTING LITERATURE** · Tomáš Jakl and Luca Reggio, [On the Axioms of Arboreal Categories](https://arxiv.org/abs/2603.21841), preprint (2026), Theorems 16 and 26. The path functor has a Street fibration structure under their hypotheses. This is prior art for transporting paths. For FND-005, what are the cartesian lifts in the proposed base? An indexed list of interfaces alone supplies no such theorem.

**DIRECT PRIOR ART** · Ugo Dal Lago and Martin Hofmann, [Bounded Linear Logic, Revisited](https://arxiv.org/abs/0904.2675), LMCS 6(4), 7 (2010), §4, Theorem 4.10 and Corollary 4.11. QBAL's realizability semantics yields polynomial time on word algebras. For FND-002, can the representation and its resource polynomial be extracted from a derivation? This implication needs the specific typing rules.

**STRONG SUPPORTING LITERATURE** · Ugo Dal Lago and Giulia Giusti, [On Session Typing, Probabilistic Polynomial Time, and Cryptographic Experiments](https://arxiv.org/abs/2207.03360), CONCUR 2022, long version Theorem 4.10. Each typing derivation supplies a polynomial bound on reduction cost. This is a prior operational benchmark for FND-002. Which operations preserve typability when processes are connected? The theorem does not certify every external environment.

**Integration decision.** Keep logical resources, execution costs and bounds on uniform programs distinct. An Ehrenfeucht–Fraïssé history has at most k moves, a modal unfolding has depth k, and a pebble history can reuse k labels without a length cap. A map G_k A → B describes a strategy. A coalgebra A → G_k A obeys counit and coassociativity and records a decomposition. Neither map comes with an implementation clock. R-002 counts affine classes and EXP-001 counts calls. Retain their native models unless a translation proves preservation of exactly those observations and costs.

## III. Oracle worlds and proof translations

[CN-006](../course-notes/CN-006-relativization-and-proof-capabilities/README.md) records the proof dependencies, the exact scope of the nonrelativizing step and a finite protocol check. The following sources bear on Q-O1, Q-O3, Q-O5 and planned FND-005. They do not establish the proposed security statements R-004, NR-006 or R-005.

**COUNTEREXAMPLE / NEGATIVE CONTROL** · Theodore Baker, John Gill and Robert Solovay, [Relativizations of the P =? NP Question](https://doi.org/10.1137/0204037), SIAM J. Comput. 4 (1975), 431–442, Theorems 1–3. Recursive oracles can give either equality or inequality. The thin-category loop is a restatement. Does a proposed argument work in each world with the same marked easy object?

**DIRECT PRIOR ART** · Jaap van Oosten, [A General Form of Relative Recursion](https://doi.org/10.1305/ndjfl/1163775438), Notre Dame J. Formal Logic 47 (2006), [preprint](https://arxiv.org/abs/math/0510189) Theorem 1.2. Adjoining a partial endofunction to a partial combinatory algebra has a universal factorization for decidable applicative morphisms representing it. Oracle adjunction itself is established. Which equality of simulations and cost transformer would survive in a bounded variant? The theorem is unclocked.

**DIRECT PRIOR ART** · Stephen A. Cook and Robert A. Reckhow, [The Relative Efficiency of Propositional Proof Systems](https://doi.org/10.2307/2273702), J. Symbolic Logic 44 (1979), 36–50, Definitions 1.3 and 1.5, Proposition 1.6. A p-simulation translates proofs in polynomial time while preserving the proved statement. It transfers polynomial boundedness in the stated direction. For Q-O3, can the deterministic fragment recover that commuting triangle? A randomized interaction requires more than an output equality.

**BENCHMARK / POSITIVE CONTROL** · László Babai and Shlomo Moran, [Arthur–Merlin Games: A Randomized Proof System, and a Hierarchy of Complexity Classes](https://doi.org/10.1016/0022-0000(88)90028-1), JCSS 36 (1988), 254–276, Theorems 3–4 and §3. Fixed public-coin levels starting with Arthur at k ≥ 2 collapse to AM. This standard construction changes the protocol. Does a proposed translation account for amplification and message length, or merely exchange moves?

**STRONG SUPPORTING LITERATURE** · William Aiello, Shafi Goldwasser and Johan Håstad, [On the Power of Interaction](https://doi.org/10.1007/BF02122692), Combinatorica 10 (1990), 3–25, §5 Lemma 5.1. A weak one-query game has an average/maximum tree representation. The representation is prior art. Which dependence on transcript and oracle is lost by merging nodes? The cited lemma alone does not cover polynomially many adaptive queries.

**BENCHMARK / POSITIVE CONTROL** · Adi Shamir, [IP = PSPACE](https://doi.org/10.1145/146585.146609), JACM 39 (1992), 869–877, main theorem, PSPACE-to-IP direction. This establishes the unrelativized containment needed here. It promises neither an efficient prover nor an equivalence of strategies. How does the verifier evaluate the last algebraic claim?

**STRONG SUPPORTING LITERATURE** · Scott Aaronson and Avi Wigderson, [Algebrization: A New Barrier in Complexity Theory](https://doi.org/10.1145/1490270.1490272), ACM Trans. Comput. Theory 1 (2009), art. 2, [author text](https://www.scottaaronson.com/papers/alg.pdf) Definitions 2.1–2.3 and Theorem 3.7. Their polynomial-query-length PSPACE inclusion supplies the verifier with an extension oracle. This already distinguishes two access models. Is that capability explicitly present in the target?

**COUNTEREXAMPLE / NEGATIVE CONTROL** · Adam Bouland, Andrew Huang, Anand Natarajan, Itay Shalit and Avishay Tal, [BQP ⊆ IP Does Not Relativize](https://arxiv.org/abs/2609.25680v1), preprint (2026), §§4–6, Corollaries 6.7–6.8 and Appendix C. One classical oracle defeats single-prover classical verification for some relative BQP language, even allowing an unbounded prover. A universal translation with those signatures is ruled out. At which step does a proposed translation need more access? This leaves ordinary BQP ⊆ IP intact.

**BENCHMARK / POSITIVE CONTROL** · Scott Aaronson, Anand Natarajan, Avishay Tal and Ági Villányi, [A Relativizing MIP for BQP](https://arxiv.org/abs/2604.11952v2), preprint (5 October 2026 revision), Theorems 10 and 18 and Lemma 19. An adaptive proof oracle leads to a classical multiprover protocol for every ordinary oracle. Can the model enforce identical answers at identical local views? The result gives no single-prover simulation.

**COUNTEREXAMPLE / NEGATIVE CONTROL** · Alper Cakan, [Separating QMA from QCIP with a Classical Oracle, or, the Power of Quantum Proofs over Classical Interaction for Quantum Verifiers](https://arxiv.org/abs/2610.03648v1), preprint (2026), Definitions 1–2, Lemma 1 and Theorems 4, 6 and 7. One fixed Boolean oracle separates a unary QMA language from polynomial-round QCIP. Can a translation keep the same quantum verifier model while replacing the witness channel? A larger round bound within polynomial resources cannot guarantee this for all oracles. No ordinary separation follows.

**STRONG SUPPORTING LITERATURE** · Mohammed Barhoush, [Quantum State Search with Classical Interactive Advice](https://arxiv.org/abs/2610.25657), preprint (2026), §1, Theorem 2 and concurrent-work discussion. The UniqueQMA comparison uses a quantum oracle. The restriction on the witness and the kind of oracle both change. For CN-006, would a comparison silently give a unitary oracle in place of coherent access to Boolean data? Keep the two tests separate.

## IV. What survives forgetting?

**DIRECT PRIOR ART** · Samson Abramsky, [Notes on Presheaf Representations of Strategies and Cohomological Refinements of k-Consistency and k-Equivalence](https://arxiv.org/abs/2206.12156), working notes (2022), Propositions 5.1–5.2. With k at least the maximum relation arity, global sections of the strategy presheaf correspond to homomorphisms. CN-001 and NR-005 can separate compatibility from evaluation in an existing model. Who supplies the compatible family, and how is it indexed?

**BENCHMARK / POSITIVE CONTROL** · Stephan Felber, Bernardo Hummes Flores and Hugo Rincon Galeana, [A Sheaf-Theoretic Characterization of Tasks in Distributed Systems](https://arxiv.org/abs/2503.02556), preprint (2025), Theorem 20, Example 21 and Theorem 26. A terminating decision map corresponds to a section on an execution cut with causal consistency. The finite-slice result discusses finite-time computation. For the efficient-section question, what is the cost of producing the cut as the input grows? No uniform polynomial bound follows from finiteness.

**DIRECT PRIOR ART** · Mihir Bellare, [A Note on Negligible Functions](https://doi.org/10.1007/s00145-002-0116-x), Journal of Cryptology 15 (2002), 271–284, Definitions 2.5–2.6 and Theorems 3.2 and 3.7. A countable family of individually negligible functions admits one negligible envelope with individual starting thresholds. Theorem 3.7 characterizes the general case by countable majorization. This settles the eventual-envelope question in [NR-003](../negative-results/NR-003-security-quantifiers/README.md). May all terms in a growing hybrid use the envelope at the same parameter? That needs control of the thresholds for the active indices. The pointwise supremum can still be one.

**DIRECT PRIOR ART** · Anne Broadbent and Martti Karvonen, [Categorical Composable Cryptography: Extended Version](https://arxiv.org/abs/2208.13232), LMCS 19(4), 30, 2023 volume, published 2024, Theorems 4.6, 5.9 and 5.11. Attack models and metric/asymptotic resource conversions already support monoidal closure and specified functorial transfers. For FND-002 and R-004, which comparison actually respects their attack model and enrichment? Fixed observer budgets do not automatically do so.

**DIRECT PRIOR ART** · Pooya Farshim, Martti Karvonen, Andre Knispel, Markulf Kohlweiss and Philip Wadler, [UC, Categorically: Rigorous Diagrammatic Proofs](https://arxiv.org/abs/2608.04521v2), preprint (17 December 2026 revision), Definitions III.3 and III.5, Theorems III.8, III.12–13 and IV.6. Composition-compatible indistinguishability enters as a hypothesis. Static emulation requires a simulator for each adversary, with indistinguishability tested across environments. A dummy-adversary theorem and composition are already available. For R-004/NR-006 check closure before applying either. For R-005 specify shared state and the simulator interface independently. A numerical game inequality alone supplies no simulator.

**STRONG SUPPORTING LITERATURE** · Jesse Sigal, Danel Ahman, Pooya Farshim, Dylan Kerr, Markulf Kohlweiss, Sam Lindley and Sabine Oechsner, [UCFX: Effects and Handlers for Universal Composability](https://arxiv.org/abs/2612.28785), preprint (17 December 2026), Theorem 3.1. Their typed boxes and handlers already express control transfer and legal communication operationally. Type safety allows an infinite run. For FND-002 and planned CN-009, which additional argument bounds the cost of a well-typed interaction? The theorem by itself gives neither a clock nor an emulation proof.

### Three distinct uses of observation

Each entry here is **METHODOLOGICAL ANALOGUE ONLY** and has status **analogy only** for this programme. No computational result or novelty claim rests on physical evidence.

* Paul Raux, Alexander M. Maier and Udo Seifert, [Lower Bounds on Entropy Production from Dynamical Correlation Functions](https://doi.org/10.1103/h28h-g7g7), Phys. Rev. E 114, 054139 (2026), [v2](https://arxiv.org/abs/2608.03619v2), §§III–IV, Eqs. (30), (34). Correlation asymmetry bounds a hidden rate at finite lag in stationarity and in the short-lag limit under time dependence. A one-sided bound may survive incomplete observation. In EXP-001, how informative is the best lower bound using rank and size alone?
* Jie Gu, [Excursion-Resolved Thermodynamic Inference without Observing Reverse Transitions](https://arxiv.org/abs/2609.39205v2), preprint (2026), Eqs. (1), (4), (9). Equality of source and target sets enables recovery of a boundary kernel from waiting-time laws. A spanning boundary identifies the generator in this model. This is a **sufficiency** example. For NR-005, which additional data make a specified evaluation problem well-defined? A sparse observation can still be informative.
* Andrey V. Dobrynin and Anastasia Stroujkova, [When Time-Reversible Sensor Records Require Hidden Dissipation](https://arxiv.org/abs/2611.24898v1), preprint (2026), Eqs. (5)–(7) and Fig. 2. The infimum over compatible stationary finite-state Markov realizations with even variables can be positive despite a reversible record. At kinetic matching the infimum can vanish while the sensor still dissipates. In EXP-001, can an attained minimum across presentations be mistaken for the actual cost of each presentation?
* Haobo Ma, Wenlin Zhang and Jie Gu, [Inferring Entropy Production from Correlation Asymmetry](https://arxiv.org/abs/2611.38858), preprint (2026), Fig. 3 and references 27, 35. Their comparison of bounds motivates checking whether one observable estimate dominates another on a fixed family. No change to the mathematics of EXP-001.

**Elementary deduction, independent of those papers.** Take a set of presentations D and the object observation u induced by U, choosing equality or specified isomorphism classes in advance. Work on the image of u. A scalar q factors uniquely there as h ∘ u iff it is constant on every fibre. Necessity is substitution. For sufficiency assign the common value. With extended nonnegative costs the infimum and supremum on a fibre give the sharp pointwise bounds using only u. Refinement shrinks the compatible set. No efficient procedure, factorization on morphisms or stability under approximate observations follows. For real-valued q, two presentations at the same observation differing by d force worst-case absolute error at least d/2 by the triangle inequality.

* **Verified finite computation, inherited** from [EXP-001 §§4–5](../experiments/EXP-001-linear-oracle-capabilities/README.md). Among the experiment’s 12 allowed forms in dimension four, with its two-dimensional target fixed and nonzero target-only queries excluded, there are 312 four-element sets of rank four. The exact costs split 96 at three and 216 at four. The sharp interval is [3,4]. The example survives recording the whole span or the abstract unmarked matroid. This uses the published table, without rerunning the solvers.
* **Elementary deduction.** NR-003 is a different application. Observe an indexed sequence of functions only through their individual negligible-equivalence classes. The zero sequence and the sequence of singleton indicators agree after observation. Taking representative-wise pointwise supremum gives zero and one. Failure is descent of an operation. NR-005 concerns a presentation of a family and a fixed access policy. A single realized instance can be hard-coded, so fix the uniform quantifier before comparing policies. Neither observation is an asymptotic lower bound for an explicit function.

## Search record and exclusions

Search date 2026-12-23. We followed references from the priority papers, searched exact titles and arXiv identifiers in web and full-text literature indexes, then checked candidate links in the citing text. Inclusion records a mathematical dependency or a named counterexample. The arrow below means *cites*, regardless of first posting date.

| Verified link | Evidence |
| --- | --- |
| Barto–Hadek–Zhuk → Hadek–Jakl–Opršal → Barto et al. | Text after Theorem 6.11 and [HJO26], then §§4.2–4.3 and [4] in v3 |
| Aaronson et al. v2 ↔ Bouland et al. | Introduction and [BHN+26] in the October revision, §1 and [2] in the September paper |
| Barhoush → Cakan | Concurrent-work paragraph and [17] |
| Jakl–Reggio → Abramsky–Laure–Reggio | Reference [2] to the earlier preprint |
| Jakl thesis → Abramsky–Laure–Reggio, Jakl–Marsden–Shah, Jakl–Reggio | Bibliography [5], [64]–[68] |
| Ma–Zhang–Gu → Gu and Raux et al. | [27] and [35], plus the explicit comparison at Fig. 3 |

**NOT RELEVANT ENOUGH — DO NOT INCORPORATE** · Samuil Petkov, [Entropy Production under Hidden-State Reduction: Exact Safety and Non-Testability](https://arxiv.org/abs/2611.00657), preprint (2026), §1 and [9] citing Gu. Its hidden-state restriction and statistical observation window have no counterpart in the present exact tables. Reconsider only with a specified sampling model.

No independent forward citation was confirmed here for Dobrynin–Stroujkova, the habilitation itself or the 17 December UC revision. That is a search limit. Related work and author overlap were not counted as citations. Searches on categorical proof complexity, restricted morphisms and definitions of one-wayness did not establish any additional equivalence to these notes. No novelty clearance for those topics follows.

## Research triage

**A. Add immediately as literature.** The finite-template transfer chain, graded categories, game comonads, p-simulation and the paired IP/MIP controls belong in the core reading route.

**B. Changes current notes.** Qualify FND-001's reduction class, FND-002's prior art, R-003's resource interpretation and NR-003/005's distinct failures of descent and realization. Bellare’s eventual bound is compatible with the failure of pointwise suprema. Preserve the scopes of R-001/002, the finite data and the numbered queue.

**C. Worth a reproducible experiment.** CN-005 and CN-006 include small exact checks. The 15 challenge partitions in CN-006 test which replies may depend on each observation. All 60 combinations of partition, acceptance rule and input agree with exhaustive enumeration. Next compare multigraph witness counts before and after merging parallel walks.

**D. Potential new theorem or negative result.** Record the two-sort caveat and the separation of reduction notions in CN-005, and the conditional impossibility of uniform oracle-wise translation in CN-006, as elementary deductions. None merits a new numbered result on present evidence.

**E. Interesting but keep out of this repository's evidence for complexity.** The thermodynamic models, any assertion that all categorical arguments relativize, and any identification of a logical depth bound with uniform execution time.
