# Foundations — preliminary mathematical memorandum

Status: working draft and review target. The elementary observations below are sanity checks, not claims of novelty. FND-001–003 are planned as separate, self-contained notes.

## 1. A category of reductions

Fix a finite alphabet with at least two symbols. Let objects be languages over the alphabet. A morphism from A to B is a total polynomial-time computable function f on strings satisfying

    x ∈ A  ⇔  f(x) ∈ B.

Use extensional equality of functions; identities are identity functions and composition is ordinary function composition. Closure under composition follows because the length of the intermediate output and the running times are polynomially bounded in the original input length. This is a concrete candidate category for deterministic many-one reductions, not a model of every kind of computation.

The underlying reachability preorder records A ≤ B when there exists a morphism A → B. Its quotient by mutual reachability records polynomial many-one degrees. The original category retains distinct reduction functions; the preorder forgets them.

### Elementary benchmark: collapse inside P

If A and B are nontrivial languages (neither empty nor universal) in P, then A ≤ B and B ≤ A. Choose fixed strings y in B and z outside B. Decide A in polynomial time and output y on acceptance, z on rejection. The reverse reduction is analogous.

Consequently, any invariant taking values in a partially ordered set that is monotone under all these reductions is constant on the nontrivial languages in P. The same mutual-reducibility argument applies to all NP-complete languages.

This does not make the category useless. It identifies a constraint on the kind of invariant that could possibly distinguish finer behaviour. A purely degree-level invariant cannot distinguish mutually reducible problems.

## 2. What would count as an obstruction?

Suppose I is a map from objects to a partially ordered set such that A → B implies I(A) ≤ I(B). If I(A) is not ≤ I(B), no such morphism exists.

The implication is elementary. The research burden is in the construction of I: it must be well-defined, nontrivial, monotone under the full morphism class in question, and independently evaluable in relevant examples.

Indeed, for any fixed language L, define I_L(A)=1 if L ≤ A and 0 otherwise. This is monotone by composition. Choosing L=A characterizes whether A reduces to B, but computing the value simply asks the original reduction question. Such tautological invariants are not progress toward a lower bound.

**Candidate research question:** Can a computable or otherwise independently tractable invariant be derived from definability, algebraic structure, compositional structure, or a justified resource model, such that it yields useful obstructions not already encoded in the definition of the reduction relation?

**Failure test:** An invariant that works for a restricted subclass of maps may be valuable, but ruling out that subclass does not rule out all polynomial-time algorithms unless an additional representation or completeness theorem establishes the connection.

## 3. Non-invertibility is not cryptographic one-wayness

Use a family of finite maps f_n: {0,1}^{n+1} → {0,1}^n given by f_n(x,b)=x. These maps are non-injective and hence lack two-sided inverses. Nevertheless, given any output x, an algorithm returns (x,0) as a preimage in linear time. It also constructs distinct inputs (x,0) and (x,1) with the same output.

A categorical characterization equating mere non-isomorphism with one-wayness or collision resistance therefore fails even in this toy family.

For bijective families, a more interesting comparison is between all family maps and uniformly efficiently computable family maps. A bijective map may possess a mathematical inverse without possessing an inverse morphism in a resource-bounded category. Even this distinction concerns efficient exact inversion; cryptographic security requires an explicit experiment, distribution, security parameter, adversary model, and bound on success probability.

**Candidate research question:** What additional structure on objects and morphisms captures the adversarial, distributional, compositional and resource-sensitive content of security definitions without losing their quantifiers?

## 4. Logical structure

A separate track will compare interpretations of finite relational structures and resource-bounded reductions. The important task is not to show that logical interpretations can be composed, but to identify precise hypotheses under which definable transformations correspond to computational reductions, and to determine which lower-bound arguments survive that correspondence.

Do not treat a first-order non-definability result as a polynomial-time lower bound without a theorem bridging that gap. Investigate both directions of the proposed correspondence, encoding dependence, order and arithmetic assumptions, and uniformity.

## 5. Review targets

1. Is the reduction category above the right baseline, or should the starting objects already include representations, promise conditions and witnesses?
2. What information does the reachability preorder discard, and can retaining actual reduction morphisms recover useful information?
3. Can apparently natural candidate monotones be dismissed immediately by mutual reducibility, encoding changes, padding, or trivial factorization?
4. Which restrictions on morphisms have known separation results, and what would justify transporting those results to a stronger resource model?
5. Which categorical and finite-model-theoretic treatments already exist, and what remains a concrete, tractable open problem?

The first milestone is a defensible restricted result or a precise negative result, with counterexamples and literature provenance. No unrestricted hardness claim is made here.
