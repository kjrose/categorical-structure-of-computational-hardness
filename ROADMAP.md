# Research Roadmap

**Status:** Updated 2026-12-23. The affine laboratory and existing theoretical queue retain their priorities. Two working course notes now supply tests for reduction and proof translations. No novelty or peer review is claimed.

## 1. The question and its constraints

Can independently motivated structural properties of computational transformations produce useful obstructions to efficient computation? The category Red of unrestricted polynomial-time many-one reductions is the calibration model, not the only category under consideration.

The review established three useful limitations: mutual reducibility collapses monotones; a Rice-type argument rules out total computable nonconstant monotones from arbitrary NP-verifier descriptions; complementation makes acceptance polarity invisible in bare Red. These statements constrain the proposed methods. They do not establish that another mathematically meaningful characterisation cannot yield a new proof technique.

The numbering below replaces the provisional identifiers in the founding prospectus. Subsequent notes should preserve assigned IDs of substantive notes. The previously planned but unwritten search/promise foundation and basic categories course note are now provisionally FND-004 and CN-008, respectively, to accommodate the new FND-002 and CN-001; their scope is unchanged.

## 2. Notes now available

| Note | Research content |
| --- | --- |
| [FND-001](foundations/FND-001-polynomial-time-reductions/README.md) | Red, degree collapse, hom-structure and calibration |
| [NR-001](negative-results/NR-001-computable-monotones/README.md) | Monotones, reduction-closed classes, and the Rice-type obstruction |
| [NR-002](negative-results/NR-002-complementation-symmetry/README.md) | Complementation, intrinsic definability, and bounded existential projection |
| [R-001](results/R-001-products-and-decidability/README.md) | Product existence implies decidability; conditional strengthening under joint honesty |
| [NR-003](negative-results/NR-003-security-quantifiers/README.md) | Pointwise supremum failure; resource-indexed security guarantees |
| [R-002](results/R-002-affine-reductions/README.md) | Affine reductions, essential dimension, restriction shadows and reconstructed decks through five variables |
| [NR-004](negative-results/NR-004-sparse-expansions/README.md) | Sparse idealised oracle relations can encode substantial computational information |
| [FND-002](foundations/FND-002-resource-graded-security-semantics/README.md) | Resource-graded executions and witnessed security reductions; working foundation |
| [R-003](results/R-003-resource-graded-modalities/README.md) | Graded necessity laws and failure of fixed-budget idempotence; elementary benchmark |
| [NR-005](negative-results/NR-005-gluing-and-efficient-computation/README.md) | Extensional sections need not be efficiently realizable; oracle inversion benchmark |
| [CN-001](course-notes/CN-001-forcing-and-computational-semantics/README.md) | Course note on forcing, sheaves and computational semantics |
| [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md) | Fixed-template reductions and a two-element counterexample to a converse |
| [CN-006](course-notes/CN-006-relativization-and-proof-capabilities/README.md) | Proof translations under changes of oracle, witness and prover access |

The preliminary [foundations memorandum](foundations/README.md) preserves the original motivation. The current numbered notes supersede its provisional plan as a current index.

### Review provenance and limitations

The first review identified existing work on categorical complexity, search reductions, descriptive complexity, composable security and structural obstruction theories. The second review corrected several overstatements: hom-set cardinality requires nontrivial objects, failure of an obvious product construction does not preclude other products, and categorical arguments are not automatically relativizing.

Subsequent independent analysis corrected the honesty hypothesis for product projections, derived the unconditional decidability theorem, found a sparse-relation counterexample, reproduced the four-variable reconstruction experiment and extended it to five variables. It also identified the distinction between unnormalised nonlinearity and normalized correlation, and between behavioural equivariance and the actual oracle interface.

These corrections are incorporated in the notes. The private review memoranda are not public papers; their bibliographic leads still need checking against the original publications.

## 3. Near-term priorities

### A. Finite affine laboratory (highest experimental priority)

- **Q-B2 (hyperplane reconstruction):** Does the hyperplane deck determine a period-free Boolean function up to input-affine equivalence in all dimensions? The computation in R-002 establishes the claim through five variables (350 period-free classes; all 382 classes have distinct decks at dimension five). This is not a proof for higher dimensions.
- Test dimension six using canonical representatives, orbit methods, targeted families and reproducible counterexample search rather than enumerating all truth tables.
- **Q-B3 (restriction shadows):** Seek independently evaluable invariants that distinguish cross-dimensional non-reducibility. Establish precisely what the deck captures versus the full set of restriction-quotient classes.
- **Q-B4 (order structure):** Determine whether essential dimension defines a genuine rank function on the period-free poset and which classes of invariants are monotone. Distinguish strict monotonicity from gradedness in the cover-relation sense.
- Check Lehtonen's clone-subfunction orders, affine-equivalence classification and reconstruction literature before any novelty claim.

### B. Categorical structure and computability

- **Q-P1 (products):** Characterise decidable languages admitting self-products. If a self-product exists, its paired map has image the membership-agreement relation; does joint honesty follow, or is there a counterexample?
- **Q-A (rigidity):** Classify equivalences of Red and Red°. Determine how much of language and algorithm structure is recoverable from endomorphism monoids and distinguish categorical definability from a decision procedure.
- **FND-004 (planned; previously FND-002):** Search and promise problems, witness relations, and a benchmark dictionary for worst-case inversion. Check exact hypotheses of worst-case one-wayness and p-isomorphism results; do not confuse them with average-case cryptographic security.

### C. Resource-indexed cryptographic security

- **Q-S1 (FND-002 working foundation):** A modest category of witnessed security reductions now has explicit resource grades, identity, composition and an elementary transfer argument. Its relationship to probabilistic executions and a resource-sound internal language is still open; NR-003 remains the quantifier design constraint.
- Compare concrete security, black-box and non-black-box reductions, and categorical composability. Start with toy games and known benchmarks before studying assumptions.
- Planned follow-up: formalize search, worst-case and average-case inversion, preimage versus collision resistance, and keyed families separately.

### D. Model theory, definability and generic computation

- **Q-M4:** Investigate computation over structured expansions of a generic cyclic group. The sparsity-only hypothesis fails (NR-004); consider resource-bounded, definable or operationally constrained expansions, and distinguish random from adversarially chosen relations.
- **Q-M5:** Establish which interpretations between structures preserve the relevant resource bounds. No transfer to general polynomial-time algorithms without a bridging theorem.
- **Q-F:** Compare behavioural equivariance, trace-level equivariance, pointer-only oracle interfaces and random-label models. Review existing generic-group models and their actual lower-bound proofs; naturality alone is not a lower bound.
- **FND-003 (planned):** Calibrate logical interpretations and counting width against the game-comonad results in the December 23 review. Use CN-005 to distinguish an exact test for a restricted class of reductions from a sufficient condition in a larger class. State a separate cost bound for each instance translation.

### E. Topos semantics and resource-aware local-to-global obstructions (highest literature priority)

- **Q-T1 (forcing):** Reconstruct Lambert (2021), especially §§3, 8 and 10. Relate ordinary execution forcing to the graded laws in R-003; consider future cosieves, opposite-category sites, sheaves/cosheaves and Isbell duality only with explicit variance and proved topology axioms. Resolve the surjectivity issue without assuming all estimator values reachable.
- **Q-T2 (effective sections):** Separate the existence of a section from efficient, uniform, probabilistic realization. Read NR-005 and the [efficient section/gluing research question](conjectures/efficient-section-obstructions/README.md); benchmark first on trivial sites and finite oracle games, then on nontrivial task sheaves.
- **Q-T3 (probabilistic composition):** Study the December 17, 2026 revision of Farshim et al., and Broadbent–Karvonen, before enriching FND-002. Prove resource soundness, context compatibility, and advantage-loss laws. Compare quantitative realizability, bounded linear logic and the categorical complexity literature.
- **Q-T4 (genuine structural obstruction):** Seek a sound, independently evaluable obstruction to efficient realization, not simply failure of extensional gluing or a restatement of the optimum running time. No hardness conclusion has been obtained.
- Read [the December 21 literature audit](references/2026-12-21-topos-resource-semantics.md), which records Lambert’s single indexed direct citing paper and flags its variance, terminal-sheaf and algorithmic-realization proof obligations. Keep the finite affine laboratory as the highest experimental priority.

## 4. Background course notes (working and planned)

| ID | Scope |
| --- | --- |
| [CN-001](course-notes/CN-001-forcing-and-computational-semantics/README.md) | Forcing, sheaves and computational semantics (working course note) |
| CN-008 (planned; previously CN-001) | Categories, reductions, degrees, p-isomorphisms and structural complexity |
| CN-002 | Worst-case inversion, honesty and standard one-wayness notions |
| CN-003 | Average-case complexity, security games and concrete resource bounds |
| CN-004 | Finite model theory, interpretations and descriptive complexity |
| [CN-005](course-notes/CN-005-csp-and-promise-csp/README.md) | CSP and promise CSP, polymorphisms and the exact gadget criterion (working) |
| [CN-006](course-notes/CN-006-relativization-and-proof-capabilities/README.md) | Relativization, algebrization and interactive proof models (working). Natural proofs and general black-box barriers remain planned. |
| CN-007 | Boolean functions over finite fields, affine equivalence, Walsh transforms and reconstruction |

Background notes should explain known mathematics rather than claim originality.

## 5. Literature priorities

Useful verified starting points include Pauly on multivalued reductions, [Hadek–Jakl–Opršal on categorical CSP](https://arxiv.org/abs/2503.10353), [Krokhin et al. on topology and adjunction in promise CSP](https://arxiv.org/abs/2003.11351), and [Montgomery–Patranabis on monoid actions in cryptography](https://eprint.iacr.org/2024/236). Other leads include Blass, Basu–Isik, Broadbent–Karvonen, Bellare, Lehtonen, the concrete-security literature, and the generic-group and finite-model-theory literatures. Read originals and verify exact scope before asserting overlap or novelty.

The [2026-12-21 literature audit](references/2026-12-21-topos-resource-semantics.md) adds a forward citation check and annotated priority list: Lambert; Hernández–Sánchez-Soto (direct citation); Farshim et al. v2; Broadbent–Karvonen; Felber–Hummes Flores–Rincon Galeana; Chanus–Mazza; Dal Lago–Giusti; Dal Lago–Hofmann; Basu–Isik. Only the first identified citing preprint is designated a direct citation; the others are related literature. Recheck the citation index and revisions when updating this track.

The [23 December literature review](references/2026-12-23-categorical-complexity-and-proof-capabilities.md) checks the finite-template, game, resource and proof-system comparisons against primary sources. Treat ordered grades and logical resource indices as prior art. For NR-003 use Bellare’s common envelope with individual thresholds. For NR-005 record who supplies the compatible sections and how to select and evaluate one uniformly. Before proposing a new invariant, identify its reduction class and test what varies among presentations with identical observations.

## 6. Programme conventions

Motivation → hypothesis → formalisation → proof or counterexample → explanation → surviving results → open questions.

Preserve failed approaches and corrections. Label assumptions, models and sources. Reproduce benchmarks before claiming a new theorem. Substantive research notes should eventually receive self-contained LaTeX source and compiled PDFs after review; the present Markdown notes are review drafts. No general hardness conjecture has been established or refuted.


## 7. Oracle-relative capability collapse and composable computational power (new theoretical priority)

**Added 2026-12-21.** This track extends Sections C and E, rather than replacing the affine laboratory or existing model-theoretic work. Its motivation is to understand how computational categories change when new capabilities are made admissible, and what witnesses or obstructions distinguish the resulting worlds.

- [Detailed literature review: categorical UC, oracle relativity and interactive proofs](references/2026-12-21-categorical-uc-and-oracle-relativity.md). Includes Farshim et al. v2, Broadbent–Karvonen, Maurer–Renner, Hofheinz–Unruh–Müller-Quade, Meier, Maurer–Pietrzak, Baker–Gill–Solovay, Babai–Moran, Shamir, Aaronson–Wigderson, and Van Oosten.
- [Working research question: oracle-relative capability collapse](conjectures/oracle-relative-capability-collapse/README.md). Defines relative reduction categories and a thin-category benchmark: a nontrivial language L is in P^O iff L is isomorphic to the fixed easy language {1} in the polynomial oracle many-one reducibility preorder. P^O = NP^O iff the full inclusion of nontrivial P^O languages into nontrivial NP^O languages is essentially surjective. In a separating oracle world a required reverse arrow is missing. This is a restatement/calibration of classical relativization, not an independent proof of separation. Preserve actual witnesses and overhead in richer categories: mutual reduction is not necessarily an isomorphism of functions.
- **Q-O1:** Define capability-indexed, resource-transporting reduction witnesses and oracle substitution; compare with relative recursion on partial combinatory algebras.
- **Q-O2:** Seek independently evaluable obstructions to the missing arrow in restricted oracle models; reproduce both BGS worlds and the forward-only versus inverse-oracle benchmark.
- **Q-O3:** Require a proof translation to preserve completeness, soundness and resource bounds. Start with the CN-006 finite check on who observes each challenge. Then test the same proposed semantics against the ordinary-oracle BQP versus IP separation, the relativizing BQP inclusion in MIP and the QMA versus QCIP separation. Record the verifier, witness channel, prover views and oracle access separately. Reproducing the constant-round AM collapse remains a separate task.
- **Q-O4:** Relate mutually witnessed resource-aware reductions and composable cryptographic equivalence without assuming an algebraic isomorphism preserves security.
- **Q-O5:** Investigate graded oracle-adjunction/relative realizability and test relativization, algebrization and black-box limitations explicitly.

### Queue (planned, not yet reviewed results)

| ID | Deliverable | Dependencies |
|---|---|---|
| R-004 | Resource-transported observational distance; sequential/parallel composition and resource-aware dummy adversary | FND-002, NR-003, Farshim III.3/III.8/III.12; Broadbent–Karvonen §5 |
| NR-006 | Fixed-budget indistinguishability is not a congruence; random permutation context counterexample | R-004 setup, NR-005 |
| R-005 | Oracle-relative simulator-complexity lower bound; compare forward-only with inverse access | NR-005, R-004, explicit shared oracle |
| FND-005 (provisional) | Capability-indexed categories of witnessed reductions; exact transport laws and distinction from reduction degrees | FND-001/002, Q-O1/2, Van Oosten |
| CN-006 follow-up | Reproduce the AM round collapse. Extend the working note to natural proofs and black-box barriers as separate issues. | Babai–Moran, Shamir, Aaronson–Wigderson, CN-006 |
| CN-009 (planned) | Categorical composable cryptography, simulation-based security and the distinctions between game reductions and UC | Farshim v2, Broadbent–Karvonen, Maurer–Renner |

Highest next theoretical priority: R-004 and the permutation-oracle simulator example, with Q-O1–Q-O3 developed in parallel at the level of working definitions. No claim that a categorical reformulation resolves P versus NP, and no novelty claim until proof, comparison with prior art and independent review.


### Oracle laboratory — EXP-001 completed (working benchmark, 2026-12-21)

[EXP-001: Linear oracle capability lattice](experiments/EXP-001-linear-oracle-capabilities/README.md) now includes the exact structural criterion and proof, two independently implemented solvers, an analytic subspace-count cross-check, full CSV output, checksums, and regression tests. The finite model enumerates all 4,096 allowed-query regimes, crossing five query budgets (20,480 exact comparisons). Three queries suffice for 2,765 regimes; four for 780; precise recovery is impossible for 551. Among 312 full-rank four-form regimes, 96 need three queries and 216 need four. The scalable 3-versus-n basis pair shows that equal rank, size and unmarked matroid do not determine marked-target resource cost. This is a restricted query model, not a separation of standard complexity classes or a new hardness claim.

Proposed follow-up: an independent referee should check the grade-b success formula, the exact decision-tree implementation, and aggregate coset/subspace proofs. Then separate the mathematical realization theorem into a numbered R note (provisional ID R-006; preserve R-004/R-005 as already assigned). EXP-002 should investigate target-marked structural equivalence and capability augmentation; EXP-003 should examine nonlinear or noisy access and potential adaptivity gaps. Keep Q-O1–Q-O5 and the affine laboratory active.
