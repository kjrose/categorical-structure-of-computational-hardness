# R-002 — Affine reduction orders and hyperplane reconstruction

**Status:** Working draft. Elementary theorems and reproducible computational benchmark; novelty and general reconstruction conjecture unverified. 2026-12-19.

## Motivation

The unrestricted category of reductions can collapse natural structural invariants. Affine reductions of Boolean functions provide a finite laboratory where the morphisms, candidate monotones and complete small-dimensional classifications can be tested exactly.

## Formalisation

For $f:\mathbb F_2^n\to\mathbb F_2$ and $g:\mathbb F_2^m\to\mathbb F_2$, write $f\preceq g$ if $f=g\circ L$ for an affine map $L(x)=Mx+b$. Equivalence under invertible **input** affine changes of coordinates does not identify $f$ with $1+f$ in general; output changes are not allowed.

Let $T(f)=\{t:f(x+t)=f(x)\text{ for every }x\}$ be the translation-period subspace, and $LS(f)=\{t:f(x+t)+f(x)\text{ is constant in }x\}$ the linear-structure subspace. Define essential dimension $ed(f)=n-\dim T(f)$ and linear-structure codimension $lsc(f)=n-\dim LS(f)$. Passing to the quotient by $T(f)$ gives a period-free function equivalent under mutual affine reductions (projection and affine section).

## Results

**Theorem 1.** If $f=g\circ L$, then $M^{-1}(T(g))\subseteq T(f)$. In particular $\ker M\subseteq T(f)$. This follows by substituting $x+t$ into the composite. If $f$ is period-free, $M$ is injective. When $n=m$, the affine map is invertible.

**Theorem 2.** Essential dimension is monotone: $ed(f)\le ed(g)$.

By Theorem 1 and rank-nullity,
$$ed(f)\le \operatorname{rank}M-\dim(T(g)\cap\operatorname{im}M)\le m-\dim T(g).$$
The identical argument with linear structures proves $lsc(f)\le lsc(g)$. Algebraic degree is monotone under affine substitution (multilinear reduction cannot increase degree).

**Corollary.** Period-free affine classes form a partial order under induced affine reducibility, with essential dimension strictly increasing along strict comparisons. We do not assert that essential dimension is a rank function in the stronger sense that every cover increases dimension by exactly one.

**Theorem 3 (restriction characterisation).** For period-free $f,g$, $f\preceq g$ iff $f$ is input-affinely equivalent to the period-free quotient of a restriction of $g$ to an affine subspace.

For a reduction, take the image $W$ of $L$. In fact $L$ is injective since $f$ is period-free, so $g|_W$ is already period-free with respect to the affine coordinates on $W$. Conversely a restriction, followed by a section of its period quotient and the relevant affine isomorphism, gives the required affine map. This lets us enumerate subspaces instead of all affine maps.

## Negative tests: the monotones are incomplete

Take AND on two variables and NAND on three. The former has essential dimension, algebraic degree and linear-structure codimension two; the latter has three. All three inequalities hold, but AND has three zero inputs and NAND has only one. A reduction must be injective by Theorem 1, so a two-dimensional affine restriction of NAND cannot give AND. A zero-density restriction profile notices the obstruction.

The second review's computational claims about nonlinearity require a definition. For period-free representatives, the **unnormalised** minimum Hamming distance to an affine function is monotone under these reductions: restrict an optimal affine approximant of $g$ to $L(\mathbb F_2^n)$ and the number of disagreements does not increase. This is not a claim about normalized distance or maximum Walsh correlation, and arbitrary inessential dimensions can change the raw count. Other reported invariants require independent verification before recording counterexamples.

## Hyperplane reconstruction experiment

For a function of $n$ variables define its deck to be the **multiset**, including multiplicities, of input-affine equivalence classes of its restrictions to all $2(2^n-1)$ affine hyperplanes.

**Q-B2 (reconstruction).** Is a period-free Boolean function determined up to input-affine equivalence by this deck, for every $n$? No general proof or counterexample is asserted.

Independent exhaustive computation reproduced the second review through four variables, and extended it to five:

| $n$ | Input-affine classes | Period-free classes | Distinct period-free decks |
|---:|---:|---:|---:|
| 1 | 3 | 1 | 1 |
| 2 | 5 | 2 | 2 |
| 3 | 10 | 5 | 5 |
| 4 | 32 | 22 | 22 |
| 5 | 382 | 350 | 350 |

All 382 five-variable classes have distinct decks, including the non-period-free classes. The independently established input-AGL class count is 382, not 1,228; see [OEIS A000214](https://oeis.org/A000214) and Table 2 of [Thickness distribution of Boolean functions in 4 and 5 variables](https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_52_from117to135.pdf).

**Coverage argument.** Every five-variable function has an affine-equivalent representative whose restriction on the slab $x_5=0$ is one of the 32 four-variable representatives: apply the affine change of variables to the first four coordinates on both slabs. The other slab is arbitrary, so enumerating $32\times 65536=2,097,152$ candidates covers every class. Each deck uses 62 hyperplanes; the computation finds 382 distinct decks, equal to the independently published number of classes, proving injectivity of the deck map at $n=5$ conditional only on the accuracy of the enumeration and established class count. Non-period-free classes correspond bijectively to classes on at most four essential variables (equivalently the four-variable affine classes by adding dummy variables); hence 350 period-free classes.

The program builds the exact low-dimensional orbit table by translations and elementary transvections, enumerates hyperplane restrictions, records their class multiplicities, and checks periods. See [affine-hyperplane-reconstruction.cpp](affine-hyperplane-reconstruction.cpp). Compile with a C++17 compiler such as GCC/Clang and run; its output must reproduce the table and assertions. A portable bit-extraction path is available when BMI2 is not used. The five-variable completeness conclusion uses the published class count as explicitly noted.

## Open questions

- Search for reconstruction counterexamples at six variables; avoid enumerating all functions or relying on unverified class counts.
- Develop restriction shadows (the sets of classes attained by restrictions and period quotients) and complete cross-dimensional invariants.
- Determine whether any comparable pair can skip a dimension in all saturated chains.
- Compare with Lehtonen's clone-subfunction/affine-minor order and prior classification and reconstruction literature before claiming novelty.
- Investigate which invariants and morphisms remain meaningful for keyed function families or more general cryptographic constructions.

This laboratory concerns finite structured reductions, not hardness of a deployed cryptographic primitive.
