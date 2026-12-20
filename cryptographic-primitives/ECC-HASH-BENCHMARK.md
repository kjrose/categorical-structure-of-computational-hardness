# Elliptic-curve hashes: kernel witnesses and security equivalence

**Status:** Working benchmark and reconstruction exercise; established discrete-logarithm-based construction, not a claim of novel cryptography or recovery of my original course paper.

## Motivation

The original research behind this programme included a paper on elliptic-curve-based hash functions written for a cryptography course at the University of Calgary. I used computationally restricted categorical diagrams, with probability entering the admissible morphisms, to study the security properties of these functions and the possibility of proving security equivalences. The original paper is no longer available to me.

This note uses a well-known discrete-logarithm hash as a concrete benchmark for that idea. It is a modern reconstruction, not an assertion that this was the exact construction in the course paper.

## 1. The hash as a homomorphism

Let $G_\lambda$ be the prime-order subgroup of an elliptic-curve group, of order $q=q(\lambda)$, with efficient group operations, canonical encodings and public generator $P$. Let $Q$ be a uniformly sampled nonidentity group element, independent of the hash input; in the security experiments the public key contains $P,Q$ and the group parameters, but not $d=\log_P Q$. Assume that field elements and the key can be sampled efficiently (or with negligible statistical error), and that $1/q$ is negligible.

Define the Chaum–van Heijst–Pfitzmann (CHP) discrete-logarithm hash in additive notation:

$$
H_{P,Q}:\mathbb F_q^2\longrightarrow G_\lambda,\qquad
H_{P,Q}(a,b)=aP+bQ.
$$

This is a surjective homomorphism of additive groups, and it compresses $q^2$ possible inputs to $q$ possible outputs. Every fibre contains exactly $q$ inputs. This is a fixed-domain compression function; we are not asserting that it is a suitable arbitrary-length general-purpose hash or a standardized hash-to-curve construction.

## 2. Kernel, exact sequence, and the difficult witness

Since $Q=dP$,

$$
H_{P,Q}(a,b)=(a+db)P.
$$

Consequently the kernel is

$$
K=\{(-dt,t):t\in\mathbb F_q\}.
$$

As abstract groups it is isomorphic to $\mathbb F_q$ and fits into a split short exact sequence

$$
0\longrightarrow \mathbb F_q
\xrightarrow{i_d}\mathbb F_q^2
\xrightarrow{H_{P,Q}}G_\lambda
\longrightarrow 0,\qquad i_d(t)=(-dt,t).
$$

But the displayed kernel parametrization involves the discrete logarithm $d$, which the public key does not provide. A section can be written abstractly as $s(Z)=(\log_P Z,0)$, but this too need not be computationally feasible.

The problem is thus not whether the abstract kernel or a splitting exists. It is whether the relevant maps and nontrivial witnesses can be computed by the admissible resource-bounded adversary.

## 3. A precise benchmark: three security properties

Use standard uniform probabilistic polynomial-time adversaries, with public keys sampled as above. The preimage and second-preimage games use uniformly sampled inputs in $\mathbb F_q^2$. All comparisons are classical and relative to the named elliptic-curve discrete logarithm assumption.

### Collision resistance

A collision $(a,b)\ne(a',b')$ gives

$$
(a-a')P+(b-b')Q=0.
$$

Since $P$ has order $q$, $b-b'$ cannot be zero for distinct inputs in the same fibre. Hence

$$
d=\frac{a'-a}{b-b'}\pmod q.
$$

Conversely, knowledge of $d$ yields the nonzero kernel vector $(-d,1)$ and thus a collision. These are efficient witness transformations in both directions; with matching sampled keys, a collision finder and a discrete-logarithm solver on the random nonidentity target $Q$ reduce to each other with no success-probability loss.

### Second-preimage resistance

For any supplied input $(a,b)$, adding a nonzero kernel vector produces a second preimage. Conversely, subtracting a successful second preimage from the original input yields a nonzero kernel vector.

As a result, the second-preimage and collision games for this specific family are mutually reducible with the same success probabilities: convert a successful collision into a kernel vector, then add it to the supplied challenge input; in the opposite direction sample an input and run the second-preimage adversary. This is stronger than a statement about arbitrary hash functions, because it uses the additive group structure.

### Sampled-image preimage resistance

A uniform input $U\in\mathbb F_q^2$ has uniformly distributed image $Z=H_{P,Q}(U)$ in $G_\lambda$. Conditional on the key and $Z$, the original input is uniform over its $q$-element fibre.

Suppose a PPT inverter $A$ finds a valid preimage of $Z$ with probability $\varepsilon$. A reduction given a discrete-logarithm challenge $Q$ samples $U$, computes $Z$, runs $A(P,Q,Z)$ and checks whether its output $U'$ is valid and distinct from $U$. Conditional on successful inversion, $U'=U$ with probability exactly $1/q$ (the inverter never receives the original input). Therefore the resulting collision, and hence discrete logarithm, is found with probability

$$
(1-1/q)\varepsilon.
$$

This is the balanced-fibre specialization of the general compression bound in the [motivating note](README.md).

Conversely, a discrete-logarithm solver for a uniform nonidentity target can invert the uniform output $Z$ by returning $(\log_P Z,0)$; the identity element is handled separately by returning $(0,0)$. The solver's target is now $Z$, not the public key element $Q$.

Thus these three asymptotic security properties for the specified random-key family are each equivalent to hardness of its sampled elliptic-curve discrete-logarithm problem under PPT reductions. The equivalences concern these precise experiments, not equality of concrete running times or a proof that discrete logarithms are hard.

## 4. Matching diagrams: the useful and the misleading cases

### Efficient equivalence

For a public scalar $c$ and $Q'=Q+cP$,

$$
H_{P,Q'}(a,b)=H_{P,Q}(a+cb,b).
$$

The input transformation $L_c(a,b)=(a+cb,b)$ is an efficiently invertible linear shear. With identity on the codomain this gives an efficiently commuting square, and it preserves the uniform input distribution. It transports the three security games between the functions for compatible public-parameter distributions; any change of key distribution or additional public information must be accounted for.

Likewise an efficiently invertible group isomorphism $\phi:G_\lambda\to G'_\lambda$, with $P'=\phi(P)$ and $Q'=\phi(Q)$, induces the commuting square $\phi\circ H_{P,Q}=H_{P',Q'}$ with identity on the input. When the public parameters and challenge distributions are transported appropriately, the baseline security-equivalence proposition applies.

### An abstract diagram that fails to transfer security

Compare $H_{P,Q}$ with the degenerate hash $H_{P,P}(a,b)=(a+b)P$. They are isomorphic as abstract group homomorphisms for every nonidentity $Q$:

$$
H_{P,Q}=H_{P,P}\circ L_{d-1}.
$$

Yet finding a collision for $H_{P,P}$ is trivial, whereas collision finding for random $H_{P,Q}$ is equivalent to the discrete logarithm of $Q$ under the stated distribution. Computing the displayed shear would require knowing $d$; more generally an efficiently invertible square transferring the degenerate hash's collisions to the random-key family would break the discrete-logarithm assumption.

The two diagrams match in the abstract category of groups but do not admit an efficient, public-parameter-compatible isomorphism under that hardness assumption. Even though $H_{P,P}$ has easy collisions and second preimages, its sampled-image inversion is still equivalent to a discrete logarithm: any preimage of $Z$ gives $\log_P Z=a+b$. The security properties cannot be collapsed into one undifferentiated notion of hardness.

In particular, exposing $d$ alongside an otherwise identical public random $Q$ also changes collision and second-preimage security. The distribution of function arrows alone does not specify the adversary's information.

## 5. What the benchmark offers the wider programme

- A tractable example in which a kernel has an explicit abstract description but its nontrivial witnesses are computationally hard to find under a standard assumption.
- A concrete method for transferring security via admissible diagram isomorphisms.
- A conditional separation that rules out ordinary group-theoretic diagram equivalence as a sufficient criterion for cryptographic security equivalence.
- A reason to enrich diagrams with public information, representation, challenge distributions, probability and resource bounds.
- A specific next problem: characterize less restrictive diagram transformations yielding reductions even when literal efficient isomorphisms fail.

The reductions above are established or elementary benchmark arguments. The research question is whether a resource-aware categorical and model-theoretic framework can identify useful structural conditions for such reductions, prove that particular classes of reductions cannot exist, or relate further primitives without merely restating known security proofs.

## References

- David Chaum, Eugène van Heijst and Birgit Pfitzmann, *Cryptographically Strong Undeniable Signatures, Unconditionally Secure for the Signer*, CRYPTO '91. [Paper](https://chaum.com/wp-content/uploads/2022/01/Chaum-1992-Chapter-Cryptographically-Strong-Undeniable-Signatures.pdf).
- Daniel R. L. Brown, *Elliptic Curve Hash (and Sign)*, ECC 2008, includes the CHP construction in elliptic-curve notation. [Slides](https://www.hyperelliptic.org/tanja/conf/ECC08/slides/Dan-Brown.pdf).
- Phillip Rogaway and Thomas Shrimpton, *Cryptographic Hash-Function Basics*, FSE 2004. [Paper page](https://web.cs.ucdavis.edu/~rogaway/papers/relates.html).
- [Hash functions as morphisms: the origin of the programme](README.md).
