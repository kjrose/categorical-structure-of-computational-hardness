# R-001 — Categorical products and decidability

**Status:** Working draft; elementary derived result, not claimed new. 2026-12-19.

## Motivation

The usual pairing language with AND-membership does not have reduction projections in general. This does not prove that Red lacks categorical products. Instead, ask what a product universal property would force.

## Formalisation

Let $A$ be nontrivial and suppose $(P,p,q)$ is a categorical product of $A$ with itself in [Red](../../foundations/FND-001-polynomial-time-reductions/README.md). The arrows $p,q:P\to A$ are total polynomial-time reductions.

**Lemma 1 (joint injectivity).** The map $j(x)=(p(x),q(x))$ is injective.

If two distinct points have identical images under both projections, they have the same membership in $P$. A transposition of the points is a polynomial-time endomorphism of $P$ leaving both projections unchanged. Uniqueness in the product property forces that transposition to be the identity, a contradiction.

**Lemma 2 (image).** The image of $j$ is exactly

$$S_A=\{(u,v):u\in A\ \Longleftrightarrow\ v\in A\}.$$

Containment follows because both projections preserve membership. Conversely, given $(u,v)\in S_A$, let $r$ be the identity on strings except $r(u)=v$. This is an endomorphism of $A$. The product property applied to the pair $(id_A,r)$ gives $h:A\to P$ with $p h=id_A$, $q h=r$. Thus $j(h(u))=(u,v)$. QED.

## Theorem: product existence implies decidability

If a nontrivial language admits a categorical self-product in Red, it is decidable.

*Proof.* The image of the total computable map $j$ is computably enumerable, so $S_A$ is computably enumerable by Lemma 2. Fix $a_1\in A$ and $a_0\notin A$. The maps $x\mapsto (x,a_1)$ and $x\mapsto (x,a_0)$ reduce $A$ and $\overline A$, respectively, to $S_A$. Both are computably enumerable, hence $A$ is decidable. QED.

No honesty or complexity assumption on the inverse of the pair map is required.

## Honesty: a correction to the second review

The second review proposed assuming that each projection satisfies $|x|\le r(|p(x)|)$ for a fixed polynomial $r$ (and similarly for $q$). This hypothesis is impossible for a product here: at least one membership side of $A$ is infinite. Fixing a point on that side while varying the other coordinate produces an infinite fibre of either projection, contradicting pointwise length honesty.

A meaningful stronger hypothesis is **joint honesty**, $|x|\le r(|\langle p(x),q(x)\rangle|)$. Then membership in $S_A$ has polynomial-length certificates $x$ and polynomial verification; the same two reductions prove $A\in NP\cap coNP$. This is a conditional strengthening, not a proof that every product is jointly honest.

A related warning: an injective polynomial-time map need not have an NP or even decidable image without a length bound. Encode the unique canonical complete halting transcript of a deterministic machine-input pair $z$. Map a valid transcript to $1z$, and invalid strings $w$ to $0w$. The validity of a complete canonical transcript is polynomial-time checkable in its length and the tags ensure injectivity. The image on the 1-tag encodes the halting set. Thus injectivity alone cannot justify an NP bound.

## Positive benchmark

Products do exist in some cases. For $L_0$ (strings beginning with 1), both membership sides have simple shortlex ranking and unranking with polynomial bit complexity. Pair natural-number ranks separately within each side, using a polynomial-time bijection between pairs of natural numbers and natural numbers with polynomial-time inverse. This gives a polynomial-time bijection $\psi$ from strings to $S_{L_0}$ respecting the membership side of each coordinate, with a polynomial-time inverse on the image. The two projections of $\psi$ then are reductions; for any pair of reductions $f,g$ into $L_0$, their unique factorisation is $\psi^{-1}(f,g)$. This gives a product with carrier language $L_0$. (The empty string is included on the nonmember side when ranking.)

## Open questions

- Classify the decidable languages that admit a self-product in Red; the theorem is necessary, not sufficient.
- Is a product necessarily jointly honest, or is there a counterexample?
- Characterise existence of mixed products $A\times B$.
- Compare the fixed-carrier category with categories of promise problems and variable domains, where the image constraint changes.

The result is intended as a calibration point for structural categorical arguments, not an unrestricted complexity lower bound.
