# Literature audit — Topos semantics, graded security and efficient gluing

**Date:** 2026-12-21. Working research memorandum; bibliographic coverage not exhaustive. Documents the source of the new research axis and distinguishes verified direct citations, related work, and questions raised here.

## 1. Primary source: Michael Lambert (2021)

Michael Lambert, *A Topos View of Blockchain Consensus Protocols*, [arXiv:2111.07461v1](https://arxiv.org/abs/2111.07461), 14 November 2021, 17 pp. [PDF](https://arxiv.org/pdf/2111.07461). DOI [10.48550/arXiv.2111.07461](https://doi.org/10.48550/arXiv.2111.07461).

Lambert reformulates abstract correct-by-construction consensus using categorical execution states and Heyting-valued estimates. His Definition 3.2 says safety at a state is persistence of the estimate's implication into a given proposition throughout all continuations. Theorem 3.7 shows inconsistent propositions cannot be safe at states with a common future. §§5–6 derive relative forcing and modal semantics for copresheaf toposes (Theorem 6.6 and Corollary 6.9); the preliminary geometric-model construction requires surjectivity assumptions that the author identifies as unattractive for real protocols. In §8, Theorem 8.1 gives an elementary forcing characterization via the total execution object, and Theorem 8.7 proves the internal estimate-safety result. §9 studies decided propositions.

**Open problem from the author:** §10 and Remark 6.10 ask whether the consequential covariant semantics can be related to sheaves, cosheaves or an Isbell-style duality. The issue is that the total cosieve on a state is central to the forward-execution forcing argument; ordinary presheaves on the same category instead use sieves. A meaningful reformulation must track variance and the topology rather than identify the two by analogy.

**Relevance to our programme:** FND-001 studies admissible reductions; NR-002 illustrates the limitations of classical complementation invariance; NR-003 shows that security quantifiers and resource bounds cannot be flattened. Lambert gives the logical prototype for contextual safety. It does *not* supply a probability model, PPT semantics, a consensus algorithm, a liveness guarantee, or a general hardness theorem. The programme's graded extensions are independent proposals, not results attributed to Lambert.

## 2. Forward-citation audit

On 2026-12-21, the OpenAlex work record [W3212342604](https://openalex.org/W3212342604) was queried for citing works using [the cites filter](https://api.openalex.org/works?filter=cites:W3212342604). The result reported **one** indexed citing work. This is a snapshot of one index, not a universal citation count; other indexes may lag or omit preprints. Exact-title and arXiv-identifier searches also found Lambert's own seminar slides; that is not an independent citing research paper.

**Direct citing paper verified against its arXiv bibliography (reference [9]):**

Manuel Hernández and Eduardo Sánchez-Soto, *A Topos-Theoretic Interpretation of Blockchain Systems: Sheaves of Consensus and the Logic of Decentralized Truth*, [arXiv:2606.19519v1](https://arxiv.org/abs/2606.19519) (submitted 17 June 2026), [HTML full text](https://arxiv.org/html/2606.19519v1), OpenAlex W7165402958. This preprint defines histories and proposes a liveness topology, a presheaf of local views, and a sheaf of canonical state. It interprets consensus as sheafification and discusses epistemic limitations of the Yoneda viewpoint. It directly addresses the direction Lambert left open, but does not establish an equivalence to his internal forcing theorem.

### Technical review questions (not a published referee report)

- **Variance and topology (§2.2 versus §3.1):** future extensions point out of the earlier history in the history category C. They form sieves on objects of C^op, not C. But the local-views construction is a presheaf C^op→Set, on C. Reconcile the base and direction of the restriction maps, and prove maximality, stability and transitivity of the proposed covers under explicit liveness assumptions. A cover declaration alone is not a Grothendieck topology.
- **Terminal object (§3.2):** a singleton-valued state presheaf is isomorphic to the terminal presheaf, always a sheaf. Its gluing alone does not distinguish forks, determine agreement among observers, or encode a consensus protocol. A richer sheaf of admissible candidate decisions is needed to express a nontrivial obstruction.
- **Claimed sheafification (§3.3, eq. 1):** an isomorphism a(P_view)≅S_state requires a defined comparison and proof of its universal property on a justified site. Even if valid, categorical sheafification does not imply algorithmic implementation, let alone resource bounds.
- **Yoneda (§5.2):** the ordinary isomorphism maps a transformation to its component on id_h; it does not require exhaustive enumeration of every history to evaluate a given effectively accessible transformation. Computational access to the components must be separately specified. The paper's conceptual distinction between extensional global data and local algorithmic access remains interesting, but no hardness conclusion follows from Yoneda alone.

This motivates [NR-005](../negative-results/NR-005-gluing-and-efficient-computation/). We should not present Lambert's open problem as solved simply because a later paper uses sheaves. The issues above are precise avenues for checking and reformulating the proposed model, and no statement is intended about author motivations.

## 3. Related research (not verified direct citations of Lambert)

### Tier 1 — Read immediately, compare the formal definitions

1. **Pooya Farshim, Martti Karvonen, Andre Knispel, Markulf Kohlweiss, Philip Wadler**, *UC, Categorically: Rigorous Diagrammatic Proofs*. [arXiv:2608.04521v2](https://arxiv.org/abs/2608.04521v2); [IACR ePrint 2026/1605](https://eprint.iacr.org/2026/1605). Revised 17 December 2026; accepted version listed for CSF 2027. Categorical static universal composability based on symmetric monoidal networks, corruption data and composition-respecting indistinguishability; compare the exact attack/simulator quantifiers with our reduction witnesses. It is the most urgent recent paper for this programme. Do not claim novelty for categorical security composition before completing this comparison.
2. **Anne Broadbent and Martti Karvonen**, *Categorical composable cryptography: extended version*, [arXiv:2208.13232](https://arxiv.org/abs/2208.13232), LMCS 19(4:30), 2023, corrected 2024, [journal version](https://lmcs.episciences.org/12718). Their categorical simulation paradigm gives composable security with abstract attack models, and resource theories including asymptotic conversions. Compare security-preserving compositions and resource assumptions with NR-003/FND-002.
3. **Stephan Felber, Bernardo Hummes Flores and Hugo Rincon Galeana**, *A Sheaf-Theoretic Characterization of Tasks in Distributed Systems*, [arXiv:2503.02556](https://arxiv.org/abs/2503.02556), 2025; [SIROCCO brief announcement](https://doi.org/10.1007/978-3-031-91736-3_2). The task sheaf encodes local solution compatibility; global sections characterize terminating solutions in the stated task model, and cohomology describes decision-space constraints. This is a substantially more concrete benchmark for local-to-global obstructions than the informal identification of consensus with sheafification. Verify model hypotheses and whether each cohomological invariant is complete before adapting it.
4. **Baptiste Chanus and Damiano Mazza**, *A Categorical Approach to Describing Complexity Classes*, [manuscript dated 26 January 2024](https://www-lipn.univ-paris13.fr/~mazza/papers/BoolLext.pdf). Boolean extensive categories and logical functors characterize RE, NP, P, NL and P/poly by algebraic/logical restrictions on morphisms. Essential comparison with FND-001, NR-002 and the model-theoretic part of the programme. A characterization of a class is not a class separation.

### Tier 2 — Foundations for the model

5. **Ugo Dal Lago and Giulia Giusti**, *On Session Typing, Probabilistic Polynomial Time, and Cryptographic Experiments*, CONCUR 2022, [arXiv:2207.03360](https://arxiv.org/abs/2207.03360), [DOI](https://doi.org/10.4230/LIPIcs.CONCUR.2022.37). Session types from bounded linear logic with probabilistic choice and an explicit polynomial runtime theorem. Useful foundation for a computationally sound internal language.
6. **Ugo Dal Lago and Martin Hofmann**, *Quantitative Models and Implicit Complexity*, [arXiv:cs/0506079](https://arxiv.org/abs/cs/0506079), 2005; and *Bounded Linear Logic, Revisited*, [arXiv:0904.2675](https://arxiv.org/abs/0904.2675), LMCS 2010. Resource-bounded realizability and resource quantification offer concrete tools for separating logical expressibility from computational feasibility.
7. **Saugata Basu and M. Umut Isik**, *Categorical Complexity*, [paper PDF](https://www.math.purdue.edu/~sbasu/categoricalcomplexity.pdf). Categorical complexity of diagrams and functors and connections with nonuniform circuit complexity. Essential prior art for structural invariants and cost-aware presentation. Verify the definitive published version before citation in a formal paper.
8. **Stephen Awodey, Kohei Kishida and Hans-Christoph Kotzsch**, *Topos Semantics for Higher-Order Modal Logic*, Logique et Analyse 57(228), 591–636 (2014), as cited in Lambert; and Mac Lane/Moerdijk, *Sheaves in Geometry and Logic* (1992). Technical background for Lambert's relative forcing; distinguish ordinary modal models and graded resource semantics.

## 4. Incorporated research directions, status and reading path

- [CN-001](../course-notes/CN-001-forcing-and-computational-semantics/): background, no originality claim.
- [FND-002](../foundations/FND-002-resource-graded-security-semantics/): explicitly graded candidate semantics and algebra of witnessed reductions; elementary security transfer.
- [R-003](../results/R-003-resource-graded-modalities/): deterministic graded modal laws, counterexamples and endpoint factorization criterion; novelty unclaimed.
- [NR-005](../negative-results/NR-005-gluing-and-efficient-computation/): extensional section vs efficient realization; black-box permutation inversion benchmark; diagnosis of the consensus preprint's open proof obligations.
- [Efficient section and gluing obstructions](../conjectures/efficient-section-obstructions/): open programme, not a theorem or a settled formal conjecture.

Recommended reading order: Lambert §§3, 8, 10 → CN-001 and NR-003 → FND-002/R-003 → Farshim et al. v2 and Broadbent–Karvonen → task sheaves and NR-005 → explicit benchmarks for the open programme. Chanus–Mazza and Basu–Isik should also inform the pre-existing general complexity and model-theory tracks.

## 5. Literature maintenance

Re-run the OpenAlex cited-by query on a periodic literature review; supplement with Scholar, Semantic Scholar and exact-title / bibliographic searches where accessible. Record query date, identifier, and source of each direct citation; never equate index coverage with completeness. Monitor preprint revisions (especially Farshim et al.) and cite exact versions. Search also for graded modalities, quantitative realizability, computationally sound symbolic semantics, task sheaf obstruction theory and effective categorical complexity, not just Lambert's citation neighborhood.

This audit is an initial reading, not a complete systematic prior-art or peer review. New mathematical claims require independent proof checks and a more comprehensive novelty search.
