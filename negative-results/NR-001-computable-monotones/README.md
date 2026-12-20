# NR-001 — Computability limitations of monotone invariants

**Status:** Working draft; elementary deductions and Rice-type argument. Prior-art review pending. 2026-12-19.

## Motivation

Could a structural invariant supply obstructions to polynomial-time reductions, in something like the role played by invariants in topology? The key distinction is between an independently evaluable invariant and one that simply restates the reduction question.

## Formalisation

Use Red as defined in [FND-001](../../foundations/FND-001-polynomial-time-reductions/README.md). Let $I$ take values in a partially ordered set and satisfy $I(A)\le I(B)$ whenever $A\le_m^p B$. 

**Lemma 1 (degree collapse).** Mutual reducibility forces equality of invariant values. In particular, $I$ is constant on the nontrivial languages in P and on the NP-complete languages.

**Lemma 2 (down-set correspondence).** If $I(A)\not\le I(B)$, the class $D=\{X:I(X)\le I(B)\}$ is closed downward under reductions, contains $B$, and omits $A$. Conversely, any such down-set yields the binary monotone equal to zero on $D$ and one outside it. This shows equivalence of the available obstructions, not equivalence of the techniques for proving them.

## The Rice-type obstruction

Fix an effective enumeration of clocked polynomial-time verifiers, with polynomially bounded witnesses, representing every NP language. Assume $I$ is extensional: it depends on the language rather than the verifier. Say $I$ is computable from descriptions if a total algorithm takes a verifier index and returns a finite representation of the invariant value with decidable equality.

**Theorem.** Any such computable monotone is constant on NP.

*Proof for nontrivial languages.* Fix a nontrivial $A\in NP$ and a standard infinite, co-infinite NP-complete language SAT. Suppose $I(A)\ne I(SAT)$. For a machine $M$, effectively construct a clocked verifier for

$$L_M=\{0y:y\in A\}\ \cup\ \{1y:y\in SAT,\ M\text{ halts within }|y|\text{ steps}\}.$$

The simulation is polynomial-time bounded; $L_M\in NP$. If $M$ never halts, $L_M=0A$ and $L_M$ is mutually reducible with $A$ (handle all strings outside the tag by a fixed nonmember). If $M$ halts at some fixed time $T$, the SAT component lacks only inputs shorter than $T$. The finitely many exceptional inputs can be handled by hard-coded answers, and the remaining inputs are mapped by prefixing 1. Since $L_M$ has both members and nonmembers, it is NP-complete, hence equivalent to SAT. Such reductions need only exist for each fixed $M$; we do not have to compute them uniformly before learning $T$.

Computing $I(L_M)$ and comparing it with $I(SAT)$ would decide whether $M$ halts, a contradiction. Thus $I(A)=I(SAT)$.

*Trivial-language cases.* Gate SAT by the same time-bounded halting predicate, without a tagged baseline. In the nonhalting case this gives the empty language; in the halting case it differs from the infinite, co-infinite SAT by finitely many strings and is NP-complete. Using instead the language consisting of all strings on which the machine has not halted within the length bound, together with the gated SAT component, gives the universal language in the nonhalting case and a finite modification of SAT in the halting case. These two constructions equate the remaining invariant values with $I(SAT)$. QED.

## Explanation of failure

The theorem rules out a total algorithm that extracts a nonconstant monotone from arbitrary NP-verifier descriptions. The obstruction is computability, not the impossibility of mathematical reasoning. It does not rule out determining the invariant of a particular explicitly presented family by proof, nor a computable invariant on a restricted class with a different representation or morphism relation.

The original first-pass claim that an equivalent characterisation adds no mathematical power was too strong. A noncircular alternative description may yield new proof techniques.

## Surviving results and open questions

- Determine which restricted morphism classes have independently evaluable monotones.
- Distinguish a computable invariant of finite presented structures from a total invariant of an arbitrary verifier.
- Compare this argument with classical Rice-type undecidability results; no novelty claim is made until prior art is checked.
- Investigate effective bounds established by proofs rather than a total extraction algorithm.

The affine laboratory [R-002](../../results/R-002-affine-reductions/README.md) is a concrete surviving restricted model.
