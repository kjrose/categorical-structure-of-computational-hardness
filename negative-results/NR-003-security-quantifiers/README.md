# NR-003 — Loss of security quantifiers under categorical abstraction

**Status:** Working draft; established concrete-security principles and elementary deduction. 2026-12-19.

## Motivation

A category of security games must represent advantage and resource bounds, not just the existence of arrows. It is tempting to assign a single maximal-advantage function to each game and quotient out negligible differences.

## Hypothesis

For a total deterministic function family $f_n$ with finite domains and conventionally encoded security parameter, define the success probability of an inversion adversary $A$ as $\mathrm{Adv}_A(n)$, and let

$$I(n)=\sup_{A\in PPT}\mathrm{Adv}_A(n).$$

Hypothesis: negligibility of $I$ is equivalent to standard asymptotic one-way security, which instead quantifies over each individual PPT adversary.

## Counterexample

For any fixed $n_0$, a uniform machine can perform exhaustive inversion just at $n_0$ and return a dummy result elsewhere. The finite work at $n_0$ is a constant in its asymptotic running-time bound. Its success probability at $n_0$ is one since every sampled output has a preimage. Thus $I(n)=1$ for every $n$, including for any family satisfying the assumed standard one-wayness condition.

A similar argument applies to nonuniform polynomial-size circuit families with unspecified polynomial bounds: each family can contain a very large circuit at one fixed parameter. The quantifiers cannot be swapped.

On machine models with an unbounded finite control, even a sufficiently generous fixed time bound need not solve this: a machine can hard-wire the finite inversion table into its description and look up the answer at the selected parameter. The precise overhead is model-dependent; a universal-machine simulation counting description access may instead charge for this resource.

## Surviving result: resource grading

For uniform adversaries, fix a global polynomial time bound $t$ and a constant description-length bound $s$ in a specified effective machine model. Define

$$\varepsilon_{t,s}(n)=\max_{A:\ |A|\le s,\ A\text{ runs within }t\text{ globally}}\mathrm{Adv}_A(n),$$

with the maximum of an empty set set to zero. For each fixed $s$ this is over a finite family of machines. If every uniform PPT adversary has negligible success, each such maximum is negligible. Conversely each adversary belongs to some such grade, so negligibility for every grade implies standard uniform security. A pointwise time-bound definition can instead use explicit clocking to guarantee global polynomial time.

For nonuniform adversaries, take a maximum over the finite circuits of bounded size $p(n)$ for each fixed polynomial bound $p$; security is equivalent to negligibility for every $p$. The other resource parameters and the precise game must be specified.

## Quotienting modulo negligible functions

Let $a\sim b$ when $|a-b|$ is negligible. Define $[a]\preceq[b]$ when $(a-b)_+$ is negligible. This is well-defined, transitive and antisymmetric on the quotient; finite maxima and polynomial scaling respect the relation.

Pointwise countable suprema do not descend to this quotient: the individual negligible advantage functions above all represent zero, while their pointwise supremum represents one. Do not confuse the pointwise operation on representatives with an order-theoretic supremum of quotient classes.

Finite sums, polynomial scaling, and fixed positive powers **including fixed roots** preserve negligibility. A polynomial number of terms requires a uniform negligible bound on the terms; index-dependent bounds alone are insufficient. Resource losses under composition must be explicitly tracked.

## An eventual bound and the fibre test

**Established theorem from literature.** [Mihir Bellare, A Note on Negligible Functions](https://doi.org/10.1007/s00145-002-0116-x), Definitions 2.5–2.6 and Theorem 3.2, proves that for a countable family of individually negligible functions there is a single negligible envelope δ such that

    for every i there exists N_i such that for every n ≥ N_i, f_i(n) ≤ δ(n).

The threshold can depend on i. The theorem applies to countably many finite uniform program descriptions. It does not supply a common threshold for all of them. For an uncountable family the countability argument needs additional justification, such as the countable majorization in Theorem 3.7. A polynomial-length hybrid still needs a bound applicable *at that parameter* to every term being summed.

**Elementary deduction.** Observe a sequence of functions only through its sequence of classes modulo negligible differences. The all-zero sequence and f_i(n) = 1 if n = i and 0 otherwise have identical observations. In fact δ = 0 eventually dominates each f_i. Yet taking the pointwise supremum before passing to the quotient gives distinct classes, zero and one. Thus the operation fails the [fibre test](../../references/2026-12-23-categorical-complexity-and-proof-capabilities.md). The order-theoretic supremum of those identical zero classes is zero. This example needs no hypothesis about the existence of a secure primitive.

## Explanation and open questions

Security is an asymptotic statement about a resource-indexed family, not a pointwise maximum over arbitrary efficient algorithms. A category of games should preserve these resource grades and the external quantification. We have not yet constructed or proved the axioms of an enriched category.

- Define reductions between games with explicit time, description-size and advantage-loss bookkeeping.
- Verify identity and composition, and test hybrid and amplification arguments.
- Compare the proposed grading with concrete security and existing categorical composability work.
- Extend to quantum and nonuniform adversaries only after their resource models are precise.

**Prior art:** Bellare, *A Note on Negligible Functions*, Journal of Cryptology 15 (2002), 271–284, Theorems 3.2 and 3.7; concrete-security literature; [Broadbent and Karvonen, Categorical composable cryptography](https://arxiv.org/abs/2208.13232). The underlying quantifier issue is not asserted to be novel.
