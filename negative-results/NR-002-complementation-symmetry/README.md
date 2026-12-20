# NR-002 — Complementation symmetry and categorical definability

**Status:** Working draft; elementary result, prior-art review pending. 2026-12-19.

## Motivation and hypothesis

Can NP or NP-completeness be characterised solely by the abstract categorical structure of Red, without choosing a particular language or naming logical operations?

## Formalisation and obstruction

Define $C(A)=\overline A$ and $C(f)=f$. A polynomial-time function satisfies $x\in A$ iff $f(x)\in B$ precisely when it satisfies $x\notin A$ iff $f(x)\notin B$. Thus $C$ maps morphisms to morphisms, preserves identities and composition, and is a strict involutive automorphism of Red. It restricts to Red°.

**Proposition.** Any class of objects defined by a parameter-free property invariant under categorical automorphisms is closed under complementation. Therefore intrinsic definability of NP by such a property would imply $NP=coNP$.

Indeed, automorphisms preserve the stated categorical properties, and $C$ sends NP onto coNP. The implication is one-way: equality of these classes would not by itself supply a definition.

The automorphism is not naturally isomorphic to the identity: the empty and universal languages are not isomorphic. Even in Red°, a singleton and its cofinite complement cannot be isomorphic because an isomorphism is a membership-preserving bijection.

## Explanation

The bare category forgets the polarity of acceptance and rejection. The obstruction applies to the category without designated extra structure and to properties invariant under its equivalences; it is not a claim about all possible categorical formalisations.

A chosen object preserved by complement up to isomorphism need not break the symmetry in an appropriately pointed category. A chosen singleton does break this particular symmetry if the chosen object must be preserved up to isomorphism, but that does not itself make NP definable.

## Surviving result: specify witness structure

For a polynomial bound $p$, equip languages with a designated bounded existential projection operation

$$E_p(R)=\{x:\exists w,\ |w|\le p(|x|),\ \langle x,w\rangle\in R\}.$$

Then NP is exactly the collection of such projections of languages $R$ in P. Complementation interchanges bounded existential and universal projection. For example, take a bound admitting two witness strings and a relation holding for exactly one of them; existential and universal projection differ. This extra structure distinguishes acceptance from rejection and demonstrates why witness relations and search problems are natural objects. We are not assuming $E_p$ is a functor on arbitrary Red morphisms; the compatibility requirements of an enriched category remain to be established.

## Open questions

- Classify auto-equivalences of Red and Red° (including the normaliser of polynomial-time maps).
- How much independently motivated extra structure is sufficient to make a complexity class intrinsically identifiable?
- Formalise witness relations and resource-bounded witness transformations; compare with Pauly and Blass.

Related: [FND-001](../../foundations/FND-001-polynomial-time-reductions/README.md), [NR-001](../NR-001-computable-monotones/README.md).
