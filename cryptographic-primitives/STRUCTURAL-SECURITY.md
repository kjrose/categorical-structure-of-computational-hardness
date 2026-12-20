# Structural security: equivalence, composition, and perturbation

**Status:** Working research prospectus and benchmark note. The mathematical examples below calibrate the proposed framework; they are not claims of new security proofs.

## Motivation and provenance

The first stage of my original research tried to understand security equivalences between elliptic-curve-based hash functions constructed over different curves and even different algebraic groups. I wanted the relevant computationally admissible diagrams to establish when the hardness of one construction could legitimately be transferred to another.

The second stage was more general. I started asking whether the basic components of symmetric encryption and hash functions could be represented as objects and morphisms, and whether a small change to such a composition could make a secure construction insecure. The question was not simply whether a given algorithm resisted a particular attack, but why these particular arrangements of mathematical operations work so well together in the first place.

That line of thought eventually led me towards the broader study of computational complexity and the possibility of structural explanations of hardness. This note records those recollections and develops modern benchmarks. It does not purport to reconstruct the lost paper verbatim.

## 1. Three layers that must not be conflated

1. **Construction:** the represented groups, sets, circuits, functions, key schedules, and their compositions. A diagram describes how a primitive is assembled.
2. **Security experiment:** the public and secret information, sampling, accessible oracles, adversary model, and success event. It specifies what it means to break that primitive.
3. **Reduction:** an efficient transformation of attacks between experiments, with a quantitative account of computation, queries, success probability, and auxiliary information.

The same underlying construction may give rise to distinct security experiments. Efficiently invertible maps on hidden-key state spaces need not be efficiently available to a public adversary. A diagram must preserve the relevant experiment, not merely the abstract function.

## 2. Security transfer across curves and algebraic groups

Read the [elliptic-curve hash benchmark](ECC-HASH-BENCHMARK.md) for a specific example: a two-generator discrete-logarithm hash has a collision game equivalent to finding a nonzero kernel witness, and its preimage and second-preimage games are also related to discrete logarithms under specified sampling.

Consider now groups $G$ and $G'$ of common prime order $q$, public generators $P,P'$ and a uniformly efficient injective homomorphism $\phi:G\to G'$ satisfying $\phi(P)=P'$. For $Q=dP$,

$$
\phi(Q)=dP'.
$$

An algorithm for discrete logarithms in the image group solves the source problem by mapping its challenge through $\phi$ and returning the resulting scalar. If the target subgroup has order $q$ and both sampled challenge distributions match, this is an efficient reduction from the source to the target. The inverse of $\phi$ is not required for this particular witness transformation: the exponent is already a source witness.

An efficient inverse homomorphism would provide a reduction in the opposite direction. More broadly, bidirectional witness reductions may establish asymptotic security equivalence even when a literal efficient isomorphism of the represented groups is unavailable. An injection into a target with a different sampling distribution is not automatically a reduction to the target's stated average-case security game.

The MOV and related pairing-based reductions are important existing examples of genuine cross-structure reasoning: under suitable curve and embedding-degree conditions, they transfer elliptic-curve discrete logarithms to a finite-field multiplicative subgroup. Their effectiveness depends on computationally realizable maps and the target representation, not on the mere abstract isomorphism of cyclic groups. They are not unconditional equivalences between arbitrary curves and fields.

This motivates studying diagram transformations whose admissibility is justified by witness transport and challenge transport, separately for each security property.

## 3. What counts as a minor structural change?

A claim about a small perturbation needs an explicit unit of change. Possible controlled rewrites include:

- insertion, deletion or substitution of a round or other circuit component;
- changing the availability of a key-derived relation, parameter, or oracle;
- replacing a nonlinear map by an affine map, while preserving its type;
- changing the algebraic representation or group through a specified map.

These are *different* notions of structural distance. One edit in a high-level construction diagram is not necessarily a small edit in gates, statistical distance, running time or implementation cost. The granularity must be fixed in advance.

A useful test is to take a parameterized pair of constructions $C_\lambda,C'_\lambda$ differing by one such rewrite and compare the same attack game and resource model. Under a stated assumption one construction might have negligible adversarial advantage, while the other admits an explicit efficient witness or distinguisher with non-negligible advantage.

The goal is to describe the mechanism that changes, rather than defining a structural invariant to be whatever happens to be secure.

## 4. A hash benchmark: changing public information, not the primitive

The function $H_{P,Q}(a,b)=aP+bQ$ in the [ECC hash benchmark](ECC-HASH-BENCHMARK.md) has the abstract kernel

$$
K=\{(-dt,t):t\in\mathbb F_q\},\qquad Q=dP.
$$

If $d$ is hidden and the sampled discrete-logarithm problem is hard, finding a nonzero element of $K$ is hard for PPT collision adversaries. Exposing $d$ makes such a witness immediate. The function, the public-group operations, and the kernel as an abstract mathematical object have not changed at all; what has changed is the adversary's information. Second preimages become easy as well, but this does not by itself solve independent preimage challenges.

This is a controlled perturbation of the experiment, not a circuit edit. It demonstrates why the theory must keep track of public information and admissible witnesses.

## 5. A symmetric-cryptography benchmark: deleting one Feistel round

For bit strings $L,R$ of length $n$ and an $n$-bit-output round function $f$, define the Feistel permutation

$$
F_f(L,R)=(R,L\oplus f(R)).
$$

Let $f_1,f_2,f_3$ be independently keyed instances of a secure pseudorandom function family, with hidden keys and $n$ growing with the security parameter. The Luby–Rackoff theorem shows that the three-round composition is a pseudorandom permutation (PRP) against efficient forward-oracle distinguishers, assuming PRF security and negligible query-collision terms. Four rounds with independent round functions give the corresponding strong PRP guarantee against forward-and-inverse-oracle distinguishers.

The controlled rewrite here deletes one round from the three-round construction. This preserves the input and output types, invertibility, and the feasibility of legitimate evaluation, and leaves the other two secure PRF instances intact. Nonetheless, the result fails even ordinary PRP security.

For two rounds, the first half of the output is

$$
L_2=L_0\oplus f_1(R_0).
$$

Choose distinct inputs $(L,R)$ and $(L\oplus\Delta,R)$ with nonzero $\Delta$. The difference of their first output halves is always $\Delta$, independently of the round functions. Under a uniform random permutation, conditional on the first output, the probability of this event for the second output is

$$
\frac{2^n}{2^{2n}-1}.
$$

The two-query distinguisher consequently has advantage $1-2^n/(2^{2n}-1)$. The difference relation is an algebraic invariant visible under the two-round construction; adding the third independent PRF round removes this particular forced relation and the theorem establishes security in the stated model.

The claim of security on the three-round side is conditional on the PRF assumption, not unconditional. Merely failing to find this relation would not prove PRP security, and Feistel invertibility by itself implies neither security nor insecurity. It is the proof about the composed construction that makes this a useful benchmark.

## 6. Research hypotheses and falsification criteria

A possible mathematical programme is to identify efficiently checkable structural conditions on typed construction diagrams and their representations that provide either:

- a quantitative transformation of attacks, which allows established security guarantees to transfer;
- an explicit efficiently observable relation or computable witness, which refutes a particular security claim;
- a restricted class of diagrams on which a security-relevant invariant is stable under specified rewrites, together with counterexamples outside that class.

For the third direction, model theory may offer ways of formalizing definable relations and interpretation maps. Any connection to complexity must identify the computational model and show that a definability restriction actually bounds the adversary; non-definability in a chosen language is not a general lower bound.

We should test candidate invariants on secure/insecure pairs before making broad conjectures. Ordinary abstract isomorphism fails the ECC example. Invertibility fails the Feistel example. A measure of visible algebraic structure may be useful for a restricted adversary class, but absence of known algebraic relations cannot establish security against all PPT algorithms.

### Concrete next steps

1. Specify a category or other compositional structure whose objects include security experiments, and whose morphisms track probabilistic reductions and their costs.
2. Build a small library of explicitly typed cryptographic construction diagrams: groups and scalar multiplication, hash compression, XOR, affine maps, nonlinear maps, and Feistel composition.
3. Specify rewrite operations and their granularity. Build paired examples with provable attack transfer or separation, beginning with the ECC and Feistel benchmarks.
4. Compare the framework with categorical cryptography, game-based proofs, and existing reduction theories. Look for an invariant or compositional criterion that predicts a reduction or obstruction before the corresponding attack is already known.

The long-term aim is a structural explanation of computational hardness. It is not an assertion that a minor change to every secure cipher or hash destroys security, nor a claim to have proved the security of deployed primitives or resolved a general complexity conjecture.

## References and related notes

- [Hash functions as morphisms: the origin of the programme](README.md).
- [Elliptic-curve hashes: kernel witnesses and security equivalence](ECC-HASH-BENCHMARK.md).
- [NR-003 — Loss of security quantifiers](../negative-results/NR-003-security-quantifiers/README.md).
- Michael Luby and Charles Rackoff, *How to Construct Pseudo-Random Permutations from Pseudo-Random Functions* (1988). [Stanford explanatory notes and theorem](https://crypto.stanford.edu/pbc/notes/crypto/prp.html).
- Ueli Maurer and Krzysztof Pietrzak, *The Security of Many-Round Luby-Rackoff Pseudo-Random Permutations* (EUROCRYPT 2003). [Publication and summary](https://crypto.ethz.ch/publications/MauPie03.html).
- Joseph H. Silverman, *The Elliptic Curve Discrete Logarithm Problem*, lecture slides including pairing-based reductions. [Slides](https://geolis.math.tecnico.ulisboa.pt/fb/silverman%20slides%20ell%20curves%20Slides.pdf).
- Duško Pavlović, *Chasing diagrams in cryptography* (2014). [arXiv:1401.6488](https://arxiv.org/abs/1401.6488).
