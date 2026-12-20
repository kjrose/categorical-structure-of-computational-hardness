# Hash functions as morphisms: the origin of the programme

**Status:** Working introductory note — a reconstruction of the motivating idea, not a recovered paper or a claim of novelty.

## Motivation

This research programme began with a paper I wrote many years ago, which I no longer have. I was trying to represent hash functions as morphisms in categories and understand under what structural and computational hypotheses such morphisms could be one-way.

The question was not merely whether a hash function could be drawn as an arrow. Almost any function can be. The interesting question was whether the properties of the arrow, the objects it connects, and the allowed constructions on those objects could tell us something about the difficulty of going in the opposite direction.

This note reconstructs that intuition in modern cryptographic language. It is intended as the entrance to the broader programme, not as a claim that category theory alone proves cryptographic hardness.

## 1. The distinction that matters

Let $h:X\to Y$ be a hash function on a fixed-length input space. In **Set**, we have the image factorisation

$$
X\xrightarrow{q}\mathrm{im}(h)\xrightarrow{i}Y,\quad h=i\circ q.
$$

When $|X|>|Y|$, distinct inputs must share an output. Nevertheless, if $X$ and $Y$ are finite, a set-theoretic section $s:\mathrm{im}(h)\to X$ of the surjection $q$ exists: choose one representative from each nonempty fibre.

A two-sided inverse generally does not exist; a preimage selector does. Those are different statements.

The cryptographic question is whether such a selector, or even an algorithm that succeeds on a non-negligible fraction of challenges, can be realised uniformly within a specified resource bound. The image need not itself be efficiently recognisable. A conventional preimage challenge gives the adversary a genuinely sampled output.

Thus the transition from **Set** to a resource-aware setting is substantive only if the representation, resource model, randomised algorithms and success distributions are made explicit. Absence of a total efficient section is weaker than one-wayness.

## 2. Fibres and the three security games

The kernel pair of $h$ is the pullback

$$
K_h=X\times_Y X=\{(x,x'):\ h(x)=h(x')\}.
$$

Its two projections agree after composition with $h$. The diagonal $\Delta_X=\{(x,x):x\in X\}$ represents trivial collisions.

| Security property | Challenge | Categorical interpretation in Set |
| --- | --- | --- |
| Preimage resistance | Given a sampled output $y$ | Find a point in the fibre $h^{-1}(y)$. |
| Second-preimage resistance | Given a sampled input $x$ | Find a different point in the same fibre. |
| Collision resistance | Given the public hash description | Find a point of $K_h$ outside the diagonal. |

These descriptions distinguish the *search problems*, not yet their complexity. In particular, the off-diagonal part is a subset in Set; we are not assuming that a generic resource-bounded category has all the same constructions.

For a cryptographic statement, use an efficiently evaluable keyed family

$$
h_{\lambda,k}:\{0,1\}^{m(\lambda)}\to\{0,1\}^{n(\lambda)},
$$

where the public key $k$ is sampled efficiently, the lengths are polynomially bounded in the security parameter $\lambda$, and the input in the preimage and second-preimage experiments is uniform. Security means negligible success for every probabilistic polynomial-time adversary in the stated experiment. A fixed finite hash is not by itself an asymptotic security definition.

## 3. A concrete benchmark: when collision resistance implies one-wayness

Here is an elementary, established type of implication that the programme should be able to express. It combines the geometry of fibres with counting and a reduction; none of these can simply be omitted.

**Proposition (sampled-image preimage resistance under sufficient compression).** Let $A$ be a preimage adversary in the experiment above, receiving $k$ and $y=h_{\lambda,k}(x)$ for uniform $x$. There is a collision adversary $B$, with polynomial overhead, such that

$$
\mathrm{Adv}_{\mathrm{pre}}(A,\lambda)
\le \mathrm{Adv}_{\mathrm{coll}}(B,\lambda)+2^{n(\lambda)-m(\lambda)}.
$$

In particular, if the family is collision resistant and $m(\lambda)-n(\lambda)=\omega(\log\lambda)$, it is preimage resistant in this experiment.

**Proof.** Given $k$, adversary $B$ samples $x$ uniformly, computes $y=h_{\lambda,k}(x)$, and runs $A(k,y)$ to obtain $x'$. If $h_{\lambda,k}(x')=y$ and $x'\ne x$, it returns the collision $(x,x')$.

For a fixed key, writing $h=h_{\lambda,k}$, the probability that $A$ happens to return the original input is

$$
2^{-m}\sum_{y\in\mathrm{im}h}
\sum_{x\in h^{-1}(y)}\Pr[A(k,y)=x]
\le 2^{-m}|\mathrm{im}h|
\le 2^{n-m}.
$$

The first inequality holds because for each $y$ the inner sum is at most one, even for a randomised adversary. Averaging over keys, successful inversion either gives a collision or returns the original sample. The inequality follows. Under the stated compression condition, the additive term is negligible. $\square$

The categorical picture is that inversion produces a second lift of the sampled output; the probability of returning exactly the original lift becomes negligible when compression is sufficiently large. Whenever the lifts are distinct, their pair lies outside the diagonal of the kernel pair.

This theorem is conditional, and it does not prove that any particular hash is collision resistant. Its value here is methodological: we can identify exactly which structural, probabilistic and computational ingredients are required. Related hash-security implications and separations are established in Rogaway and Shrimpton (2004).

## 4. Counterexample: compression is not one-wayness

Consider the projection $p:\{0,1\}^{m}\times\{0,1\}\to\{0,1\}^{m}$, with $p(x,b)=x$.

It is not injective, has an obvious kernel pair, and compresses its input. Yet $s(x)=(x,0)$ is an efficient section, and $(x,0),(x,1)$ is an immediate collision for every $x$. Adding arbitrarily many discarded bits does not repair this failure.

So neither non-injectivity nor compression nor the existence of a nontrivial kernel pair suffices. Any categorical criterion must distinguish the ease of *finding* witnesses from their mere mathematical existence. This is precisely the sort of negative result the programme should seek early.

## 5. A second benchmark: reductions as commuting squares

Suppose a second family $h'$ is related to $h$ by maps $u:X\to X'$ and $v:Y\to Y'$ with

$$
h'\circ u=v\circ h.
$$

If $u$ is efficiently computable and injective, every collision $x\ne x'$ for $h$ yields the distinct collision $u(x),u(x')$ for $h'$. For compatible public-key sampling and efficient construction of the square, this is a reduction from finding collisions for $h$ to finding collisions for $h'$. Collision resistance of $h'$ then implies collision resistance of $h$.

This simple example gives the proposal some teeth. Diagram chasing identifies a valid transfer of witnesses, while the injectivity, computational and sampling hypotheses explain why it establishes a security implication.

An arbitrary commuting square does **not** establish a preimage reduction: the inversion challenge must be transported with the correct distribution, and a returned witness must be lifted or decoded efficiently with adequate success probability.

Efficient isomorphisms with matching transported challenge distributions give another baseline: they preserve the corresponding search security in both directions.

## 6. Where this could be useful

- **Taxonomy of primitives:** represent preimages, collisions and other witnesses using diagrams, without confusing existence with discovery.
- **Compositional reductions:** identify classes of squares and more elaborate diagrams that preserve or reflect particular security games, with quantitative loss bounds.
- **Resource-aware categories:** study efficiently realisable morphisms or graded costs, and make the external quantification over adversaries explicit instead of accidentally admitting a hidden inverse.
- **Model-theoretic constraints:** investigate whether definability, interpretability or restrictions on representations can yield genuine computational consequences. A definability separation alone is not a time-complexity lower bound.
- **Obstructions and counterexamples:** identify plausible structural invariants that fail to detect hardness, and search for restricted classes where stronger invariants do yield usable results.

The long-term ambition is to determine whether structural methods can do more than re-express known reductions: whether they can uncover new reductions, separations or lower bounds under carefully specified hypotheses. That remains open. We do not claim an unconditional proof of one-way functions, collision resistance or any general hardness conjecture.

## 7. Reading onward

Return to the [repository reading guide](../READING-GUIDE.md) for the formal framework and reviewed negative results. In particular, the discussion of resource-sensitive morphisms and the security-quantifier issue (NR-003) should be read in light of the distinctions above.

### Prior work and related reading

- Phillip Rogaway and Thomas Shrimpton, *Cryptographic Hash-Function Basics: Definitions, Implications, and Separations for Preimage Resistance, Second-Preimage Resistance, and Collision Resistance*, FSE 2004. [Author's paper page](https://web.cs.ucdavis.edu/~rogaway/papers/relates.html).
- Dusko Pavlovic, *Chasing diagrams in cryptography*, 2014. [arXiv:1401.6488](https://arxiv.org/abs/1401.6488). A particularly relevant starting point for categorical approaches to cryptographic reasoning.

These references locate the reconstructed motivation within existing research. A fuller literature review and comparison of definitions remain necessary before making claims of originality.
