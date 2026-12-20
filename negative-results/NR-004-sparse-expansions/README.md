# NR-004 — Sparsity does not preserve generic computational hardness

**Status:** Working draft; explicit oracle-model counterexample, not a cryptanalytic attack or novelty claim. 2026-12-19.

## Motivation

A model-theoretic approach to generic computation can distinguish an abstract group from a presentation that exposes additional relations. Might sparse expansions of the group preserve generic discrete-logarithm hardness?

## Hypothesis and formalisation

Fix a cyclic group $G$ of prime order $p$, with named generator $g$, written additively. In the baseline oracle model one can perform group operations and equality tests. In an expanded abstract structure, a relation is supplied by unit-cost membership queries. The density of an $r$-ary relation is its size divided by $p^r$.

Candidate hypothesis: sufficiently small relation density alone prevents an expansion from encoding computationally significant extra information.

## Counterexample

Let $b=\lceil\log_2 p\rceil$, and define a binary oracle relation $R\subseteq G^2$ by

$$R(h,ig)\quad\Longleftrightarrow\quad
0\le i<b\ \text{ and bit }i\text{ of }\log_g(h)\text{ is one}.$$

Here bit positions start at zero; the discrete logarithm is its canonical representative in $\{0,\ldots,p-1\}$. The relation is true on at most $pb$ pairs, so its density is at most $b/p$.

Nevertheless, given oracle access to $R$, an algorithm obtains each bit by querying the corresponding $ig$, which can be generated successively using the group operation. Thus $b$ relation queries and $O(b)$ group operations suffice to recover the integer logarithm. This is a counterexample in the specified abstract oracle model: the oracle itself deliberately contains the answer information, and is not asserted to be available or efficiently computable in any real group representation.

More generally, any oracle relation $R$ can be padded with $k$ coordinates constrained to equal the designated generator. Relative density decreases by $p^{-k}$ while every original query is simulated by fixing those coordinates. Unless arity or admissible queries are restricted, even arbitrarily small polynomial density is compatible with the same computational power.

## Explanation of failure

Density measures the fraction of the ambient domain on which a predicate is true. It does not measure the information concentrated within an efficiently addressable slice. Arbitrary expansions can encode answers directly. Relabelling invariance of input/output behaviour also does not, by itself, establish that an algorithm never inspects a label; a faithful operational or trace-level oracle model is needed.

## Surviving research direction

Investigate expansions whose additional relations are independently constrained by definability, evaluation cost, access restrictions, or computational resources, rather than density alone. A lower bound must name the computational model and prove that the constraints do not already permit the answer to be encoded.

## Open questions

- Which resource-bounded interpretations preserve generic-group query lower bounds, and with what overhead?
- What behaviour or trace equivalence actually characterises a pointer-only oracle algorithm?
- Compare Maurer and Shoup generic models and their different access to labels; verify Zhandry's precise comparison before formalising a naturality statement.
- Study random sparse relations separately from adversarially designed sparse relations. The counterexample rules out a universal density-only claim, not every probabilistic statement about random expansions.

**Literature leads:** Shoup, *Lower bounds for discrete logarithms and related problems* (1997); Maurer, *Abstract models of computation in cryptography* (2005); Zhandry, *To label, or not to label (in generic groups)* (2022). Check the exact model hypotheses in the originals.
