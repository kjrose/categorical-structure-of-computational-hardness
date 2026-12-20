# Hash functions as morphisms: the origin of the programme

**Status:** Working introductory note — a reconstruction of the motivating idea, not a recovered paper or a claim of novelty.

## Motivation

This research programme began with a paper on elliptic-curve-based hash functions that I wrote for a cryptography course at the University of Calgary many years ago, which I no longer have. I was trying to represent these hash functions as morphisms in categories and use that representation to understand their various security properties, including the structural and computational hypotheses under which such morphisms could be one-way.

The original approach was more specific than a representation in Set. I tried to define a category whose admissible morphisms were computationally restricted, and I found that probability had to enter the construction: deterministic polynomial time alone was not an adequate model for adversaries. The original formulation did not work as well as I wanted.

A second motivating idea was to establish the security equivalence of different hash functions, including constructions over different elliptic curves and different algebraic groups, by identifying equivalent diagrams in this resource-aware category. Could a proof about one primitive be transferred to another by showing that the relevant diagram matched? This is a recollection of the original objective, not a claim that the lost paper established the results below.

I then tried to extend this approach to the components of symmetric cryptography and more general hash constructions. Could we describe their composition through admissible morphisms, identify a small structural change that made a secure construction insecure, and explain what mathematical mechanism distinguished the two? That was the route by which this line of research led me deeper into computational complexity theory. The ambition was to explain why cryptographic constructions work, not simply to reproduce existing hardness assumptions in categorical language.

The question was not merely whether a hash function could be drawn as an arrow. Almost any function can be. The interesting question was whether the properties of the arrow, the objects it connects, and the allowed constructions on those objects could tell us something about the difficulty of going in the opposite direction.

This note reconstructs that intuition in modern cryptographic language. It is intended as the entrance to the broader programme, not as a claim that category theory alone proves cryptographic hardness.

For a concrete worked example of the original cryptographic application, read [Elliptic-curve hashes: kernel witnesses and security equivalence](ECC-HASH-BENCHMARK.md). It examines a discrete-logarithm-based compression function, relates its three security games to ECDLP, and contrasts a genuine efficient diagram equivalence with an abstract group-theoretic isomorphism that conceals a hard witness. This is a reconstructed benchmark, not a claim to have recovered the exact hash construction from the course paper.

For the broader direction that emerged from the original paper, read [Structural security: equivalence, composition, and perturbation](STRUCTURAL-SECURITY.md). It develops cross-group witness transfer, controlled changes to cryptographic constructions and security experiments, and an explicit Feistel-round example. It also identifies the constraints needed before structural statements can become complexity-theoretic claims.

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

### 5.1 A resource-aware category: what probability changes

An elementary candidate for the underlying category has objects that are uniformly represented families of finite spaces $X_\lambda$ with polynomially bounded encodings, and morphisms $X\to Y$ given by uniform probabilistic polynomial-time (PPT) algorithms inducing distributions on valid outputs in $Y_\lambda$. The simplest equality identifies algorithms with the same output distributions for every index and valid input. Composition is stochastic-kernel composition, implementable with fresh random coins; identity is deterministic and composition preserves polynomial time in this setting.

BPP is the familiar bounded-error *decision* class; for the search games here we need PPT algorithms and their actual success probabilities rather than a Boolean BPP language. This distinction is important even though the historical motivation was the move from P to BPP. We do not assert that P differs from BPP.

This is only a starting construction. We must not assume that every set-theoretic pullback or factorisation remains a categorical one in a category of stochastic morphisms. Nor should exact equality of kernels be confused with computational indistinguishability, or a commuting diagram in marginal distributions with a coupling of its outputs. A resource-aware semantics must specify the permissible observations, correlation structure, public parameters and error estimates. A quotient by approximate equality would require a separate congruence and composability proof.

### 5.2 Security equivalence from matching diagrams

**Baseline proposition (efficient arrow isomorphism).** Suppose that for each security parameter and aligned public key, two hash families $h_1:X_1\to Y_1$ and $h_2:X_2\to Y_2$ admit uniformly efficiently computable bijections $\alpha:X_1\to X_2$ and $\beta:Y_1\to Y_2$, with uniformly efficient inverses, satisfying

$$
h_2\circ\alpha=\beta\circ h_1.
$$

Suppose the public-key distributions can be transported in both directions by efficient inverse maps (or the keys are shared), and $\alpha$ pushes forward the input distributions used in the sampled-input games. Thus $\beta$ pushes forward the corresponding sampled-output distributions.

Then preimage, second-preimage and collision resistance are each equivalent for these families in the respective games. Attacks transport in both directions with identical success probabilities and polynomial computational overhead.

**Proof sketch.** For inversion, transform a challenge $y_1$ into $\beta(y_1)$, give it to an inverter for $h_2$, and map its returned candidate $x_2$ back through $\alpha^{-1}$. Commutativity and invertibility ensure that validity is preserved. For second preimages, transport the supplied input through $\alpha$ and the returned witness through its inverse; bijectivity preserves distinctness. For collisions transport both witnesses. Reverse the argument using the inverse square. Transport of the challenge distributions ensures the probabilities are preserved. Invalid witnesses can be rejected efficiently in the stated hash games.

This is an isomorphism in the arrow category of the underlying efficient deterministic maps, with additional distribution compatibility. The stochastic setting contains these deterministic maps. It is a sufficient condition, not a necessary condition, for mutual security reductions. It shows that the original diagram-matching intuition has a precise mathematical interpretation. It does not show that any particular pair of existing hashes has such a square, establish either hash's absolute hardness, or give identical concrete running times.

### 5.3 Why matching ordinary diagrams is too weak

Assume hypothetically that an efficiently computable one-way permutation $f_\lambda$ exists on $\lambda$-bit strings. Define two compressing functions

$$
p(x,b)=x,\qquad q(x,b)=f_\lambda(x)
$$

on $\{0,1\}^{\lambda}\times\{0,1\}$. They have *the very same kernel pair*, because $f_\lambda$ is injective, and they are isomorphic as arrows of Set: use the identity on inputs and $f_\lambda$ on outputs. The projection $p$ has a trivial preimage algorithm, while inverting $q$ on sampled outputs would invert the assumed one-way permutation. Both have trivial collisions (flip $b$).

The missing ingredient is the efficient inverse of the output relabelling. Neither the shape of a diagram, its ordinary set-theoretic isomorphism class, nor its fibre and kernel-pair data can be sufficient for a preimage-hardness invariant in this example. This is a *conditional separation*, not a proof that one-way permutations exist. It also shows why the equivalence must be indexed by the security game.

### 5.4 Beyond literal isomorphism: a research programme

Exact efficient isomorphism is likely too restrictive to relate many interesting real-world primitives. A more general proposal is to study a preorder of security games: write $G\preceq H$ when every PPT attack against $G$ can be uniformly transformed into a PPT attack against $H$ with at most polynomial overhead and a bound such as

$$
\mathrm{Adv}_H(B,\lambda)\geq
\frac{\mathrm{Adv}_G(A,\lambda)}{p(\lambda)}-\nu(\lambda),
$$

where $p$ is an eventually positive polynomial bound and $\nu$ is negligible. Such reductions compose with polynomial-factor and negligible-error accounting. Mutual reducibility ($G\preceq H$ and $H\preceq G$) implies equivalence of the corresponding asymptotic hardness assertions, but not equality of concrete security or of every security property of the underlying primitives.

The open research task is to identify nontrivial, checkable diagrammatic conditions that yield these reductions, especially when the vertical maps are stochastic, lossy, or only approximately distribution-preserving. We should compare the construction directly against existing categorical cryptography and game-based proof frameworks before claiming novelty. The hoped-for gain is a structural criterion for finding or excluding reductions that does more than rename the reductions themselves.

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
