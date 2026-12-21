# FND-002 — Resource-graded security semantics

**Status:** Working foundation, 2026-12-21. Definitions and elementary deductions, not a proposed proof of a hardness conjecture. Depends on [FND-001](../FND-001-polynomial-time-reductions/) and [NR-003](../../negative-results/NR-003-security-quantifiers/).

## Motivation

The original hash-functions-as-morphisms programme requires the transformations of security games to preserve more than an underlying commutative diagram. Lambert's topos semantics for consensus safety provides a useful prototype: a property is safe if it survives every admissible continuation. However, the notion of admissibility in computational cryptography is resource-dependent. Two individually affordable executions need not be affordable as a composite. NR-003 also shows why taking a pointwise supremum over every PPT algorithm at once destroys the intended security quantifier.

## Hypothesis

A resource-indexed semantics may preserve both the compositional structure of reductions and the asymptotic quantifier over uniform adversaries, permitting meaningful comparisons without asserting that all categorical equivalences imply security equivalences.

## Formalization I: executions and budgets

Let C be a small category of explicitly modelled states and executions; for the elementary example take costs in the additive ordered monoid of nonnegative integers. A cost assignment c satisfies c(id)=0 and c(g∘f) ≤ c(f)+c(g). More general resource grades may include time, memory, oracle queries, description length, or vector bounds, with a specified monotone composition operation. No single fixed-budget class is presumed to be a category. The entire admissible execution category must be closed under composition.

For a state predicate p and grade b define

$$
(\Box_b p)(w)\iff \forall f:w\to v,\ c(f)\le b\ \Longrightarrow\ p(v).
$$

This is external deterministic reachability semantics. It is neither a probability model nor automatically a modality in an arbitrary topos. Identities, composition, monotonicity in the predicate and contravariance in the budget follow from the definitions. See [R-003](../../results/R-003-resource-graded-modalities/) for proofs and the failure of fixed-budget idempotence.

To internalize this construction, first specify an ambient base (e.g. a category of cost-labelled histories), variance and a predicate doctrine. Future executions are cosieves in C, or sieves in C^op. An ordinary Grothendieck topology on either category is not supplied merely by the existence of a budget. A bounded continuation relation may fail closure under composition and therefore cannot be substituted for the full Kripke accessibility relation.

## Formalization II: games and adversary grades

Fix a uniform randomized machine model with an explicit description encoding, a security parameter n, distributions, oracle access, and a bounded nonnegative success or distinguishing advantage Adv^G_A(n) in [0,1] for each game G. Write b=(t,s,...) for a globally enforced polynomial clock t and finite description-length bound s, with other resources fixed or similarly graded. A_b is the family of eligible machines in that grade. Define

$$
\varepsilon^G_b(n)=\max_{A\in A_b}\operatorname{Adv}^G_A(n),
$$

with empty maximum zero. Include the cost of parsing/accessing descriptions in the chosen machine model, and enforce clocks for all randomness and inputs of the specified lengths. For fixed s the eligible family is finite; the definition is mathematical and is not asserted to be efficiently computable. The grade poset is directed under enlargement (choose a dominating polynomial and larger description bound). Each PPT machine belongs to some fixed grade when the encodings and clocks are chosen consistently.

By NR-003, standard uniform asymptotic security is equivalent to: for every fixed grade b, epsilon^G_b is negligible. We must **not** exchange this quantification with a pointwise supremum over all grades. For nonuniform adversaries, use finite circuit-size-bounded families at each parameter, fixing the polynomial size bound before asking for negligibility. This is a separate model.

## A candidate category of witnessed security reductions

Orient reductions G → H so an adversary against G is transformed into an adversary against H, and security of H implies security of G. A *witnessed* reduction comprises an explicit uniform transformation T on adversaries, a monotone grade transformer phi, and nonnegative loss functions a(n), delta(n), with a polynomially bounded and delta negligible. Require T(A_b) contained in A_phi(b) and, for every A in A_b and every n,

$$
\operatorname{Adv}^G_A(n)\le a(n)\operatorname{Adv}^H_{T(A)}(n)+\delta(n).
$$

The transformed adversary must implement the specified experiment, retain distributional and oracle assumptions and meet the target grade; the displayed inequality is a proof obligation, not the definition of a successful algorithm. The bound implies epsilon^G_b ≤ a epsilon^H_phi(b)+delta; a grade-dependent loss is permitted in a later version if it remains suitably bounded for each fixed source grade.

**Identity and composition.** Identity has T=id, phi=id, a=1, delta=0. If G→H and H→K have witnesses (T1,phi1,a1,delta1) and (T2,phi2,a2,delta2), take T2∘T1, phi2∘phi1, a1 a2 and delta1+a1 delta2. This follows by substitution; the additive error remains negligible and multiplicative loss polynomially bounded. Composition is associative on these witness tuples, with the same identity, because function composition, multiplication and the affine-error law are associative. Fix the model and compatible game interfaces before using the construction; quotienting witnesses by an equivalence requires an additional congruence proof. This is a deliberately modest algebra of valid reduction witnesses, not a discovery of new reductions.

**Transfer.** If H is secure in every fixed grade, then G is secure in every fixed grade: apply the inequality at fixed b and use negligibility of the target grade and closure under polynomial scaling and finite addition. This is a benchmark security-transfer principle. Two directions of valid witnessed reductions yield equivalence of the corresponding security statements, not necessarily equality of concrete advantage or practical cost.

## Explanation and surviving results

The cost-graded execution semantics preserves budget expenditure; the game-grade semantics preserves security quantifiers. They must not be collapsed into a single pointwise maximum. Distinguish the category of executions within a game from the category of reductions between games. The former motivates the graded modality; the latter transfers advantage bounds. A bridge relating them is an open construction.

We have not established that a suitable full topos, probability monad, enrichment or internal language exists for PPT computation. Ordinary topos semantics quantifies over categorical arrows, which need not be computable; a model claiming otherwise must state and prove a realizability or resource-soundness theorem.

## Open questions

1. Compare the witness construction with concrete security, resource theories and the 2026 categorical UC framework; determine what is already contained in their abstractions and which additional resource tracking is useful.
2. Can a graded doctrine or fibration express the relation between game execution and security reduction, including probabilistic kernels and uniform strategy families?
3. Which loss functions and grade transformers are closed under hybrid arguments, amplification, and a polynomial (not merely fixed) number of compositions? Uniform bounds are essential.
4. Can an efficient section or a resource-sensitive lifting property detect the existence of an inverter, collision finder or distinguisher without smuggling the desired lower bound into the definition?
5. How should quantum adversaries, nonuniform circuits, trapdoors and explicit setup changes enter the grade model? Treat each as a separate instantiation with proof obligations.
6. Test the framework first against finite oracle games and known security reductions; only then investigate nontrivial structural invariants.

## Literature

- Michael Lambert, [A Topos View of Blockchain Consensus Protocols](https://arxiv.org/abs/2111.07461), 2021, especially §§3, 6, 8 and 10.
- Anne Broadbent and Martti Karvonen, [Categorical composable cryptography: extended version](https://arxiv.org/abs/2208.13232).
- Pooya Farshim et al., [UC, Categorically: Rigorous Diagrammatic Proofs](https://arxiv.org/abs/2608.04521), v2, 17 December 2026.
- Ugo Dal Lago and Giulia Giusti, [On Session Typing, Probabilistic Polynomial Time, and Cryptographic Experiments](https://arxiv.org/abs/2207.03360), 2022.
- [Literature review and citation audit](../../references/2026-12-21-topos-resource-semantics.md).
