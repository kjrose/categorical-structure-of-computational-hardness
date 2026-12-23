# CN-005 — What the polymorphism functor determines

**Course note · 23 December 2026.** Established results and elementary checks. No claim of priority. Read with [FND-001](../../foundations/FND-001-polynomial-time-reductions/README.md) and the [literature review](../../references/2026-12-23-categorical-complexity-and-proof-capabilities.md). Numbering follows [Hadek, Jakl and Opršal, full v3](https://arxiv.org/abs/2503.10353v3) (HJO) and the [LICS proceedings](https://doi.org/10.4230/LIPIcs.LICS.2026.54).

## Question and model

When does a categorical comparison determine *existence* of a reduction? Choose finite categories S and T, including finitely many arrows. A template P consists of fixed functors A,B from S to finite sets with a natural transformation A → B. For an explicitly tabulated finite copresheaf X, yes means X → A and no means there is no X → B. The promise excludes the gap. Write Q for (A′,B′) over T. Put

    I(P)(N) = Nat(A^N, B) ≅ (Ran_A B)(N).

Powers are pointwise. A function N → M acts by precomposition with A^M → A^N. This records all minors, including identification, permutation and addition of dummy variables. The formula follows by evaluating the right Kan adjunction on the representable (−)^N (HJO Lemma 4.3). Counting operations by arity forgets this action.

## Why the reduction works

**Established theorem from literature.** HJO Theorems 4.1 and 5.1 give

    P reduces to Q by a gadget  ⇔  I(Q) → I(P) naturally
                                ⇒  P reduces to Q in deterministic log space.

The comparison points backwards. Two such maps give mutual reductions. There is no requirement that they be inverse.

1. Form the category of elements of X with projection gr X. The data of X → A are exactly a compatible selection in D = A ∘ gr X (Theorem 3.8, Lemma 3.11). A solution after applying I(P) gives X → B by the counit. Thus a no-instance admits no solution after I(P).
2. The comparison sends each I(Q)-solution to an I(P)-solution. The same D works for Q's uniform promise test. Send it back to a T-instance by taking the colimit of the powers (A′)^D(i) over the opposite indexing category. Lemmas 3.14 and 4.7 establish the two promise implications. Proposition 5.17 identifies this with (Lan_A X) ∘ A′.
3. Each D(i) is one of the fixed A(s). The bound on its size is independent of X. The powers have bounded size per summand. Quotienting by the identifications uses undirected connectivity in log space (Lemmas 2.6 and 5.11). The reverse step of Theorem 4.5 on arbitrary diagrams has no such general bound. Nothing here requires an input encoding of the whole infinite minion.
4. Conversely a gadget is a Yoneda extension of G from S opposite into T-copresheaves. Its right adjoint R satisfies **A → R(A′)** and **R(B′) → B** (Lemma 5.2 and Proposition 5.12). Use these types in the last paragraph of §5.5. Apply R to each operation, commute with finite powers, precompose and postcompose with the two maps. This yields the required natural transformation by Lemma 5.15.

For a concrete gadget replace an edge by a three-edge path. The right adjoint records walks of length three. In the 5-cycle the displacements are ±1 and ±3 modulo five, exactly the four nonzero residues. Forgetting multiplicities gives the 5-clique. Two endpoints at displacement one have three witnessing walks. The simple graph retains adjacency while losing the choice of witness (Examples 5.4, 5.6 and A.4).

## A log-space reduction with no gadget

**Elementary deduction.** Use ordinary CSPs (each template paired with itself). Both template carriers below are nonempty in every sort.

* Source A is the action of the group of order two on two points by swapping them. The indexing category has one object and an involution. An instance is a finite set with a tabulated involution. An equivariant map to A exists iff there are no fixed points. A fixed point cannot map anywhere, and every two-cycle can map to the two-cycle.
* Target B is the directed graph with vertices 0,1 and just the edge 0 → 1, seen as an edge sort with two projections to a vertex sort. A single edge is a yes-instance and a loop is a no-instance.

Scan for a fixed point with a logarithmic-space counter and output the loop if one is found, the edge otherwise. This is a uniform many-one map on valid encodings.

A binary operation on A commutes with simultaneous complementation. In particular its values at (0,1) and (1,0) are opposite. No such operation is symmetric. On B the edge component is forced and the vertex component can be minimum, which is symmetric. A natural map I(B,B) → I(A,A) must preserve fixed points of the transposition of the two input positions. This is impossible. HJO Theorem 5.1 excludes a gadget in this direction. The argument concerns reduction types even for easy problems.

## A separate check on empty sorts

**Elementary deduction, conditional on allowing empty sets.** HJO Definition 6.2 replaces a copresheaf by a structure on the product of its sorts. Before using Proposition 6.3 take the discrete category on two objects and A = B with values ∅ and {0,1}. There are four unary natural endomorphisms. The product carrier is empty and has just one unary endomorphism if empty structures are admitted. If they are forbidden, the product is outside the target convention. Thus the stated product argument needs a nonemptiness qualification or a separate treatment of empty sorts. With inhabited sorts, tuples in any one coordinate extend to full tuples, as needed in the componentwise argument. This check concerns the encoding in §6. It does not challenge Theorem 5.1 or refute the CSP dichotomy.

## Reproduce

**Verified finite computation.** Run with Python 3 and assertions enabled. The two binary counts are (all, symmetric). The script checks the small tables. The universal exclusion of gadgets uses naturality and the theorem above.

```python
from itertools import product

# Index a binary Boolean table by 2*x + y.
tables = list(product(range(2), repeat=4))
sym = lambda f: f[1] == f[2]
source = [f for f in tables if all(f[3-i] == 1-f[i] for i in range(4))]
target = [f for f in tables if f[0] == 0 and f[3] == 1]
assert (len(source), sum(map(sym, source))) == (4, 0)
assert (len(target), sum(map(sym, target))) == (4, 2)

# For a discrete two-sort diagram enumerate endomorphisms sort by sort.
maps = lambda xs: list(product(xs, repeat=len(xs)))
sorts = ((), (0, 1))
assert len(list(product(*(maps(s) for s in sorts)))) == 4
assert len(maps(list(product(*sorts)))) == 1

# Count oriented length-three walks in C5, starting at vertex zero.
ends = [sum(steps) % 5 for steps in product((-1, 1), repeat=3)]
assert [ends.count(v) for v in range(5)] == [0, 3, 1, 1, 3]
```

## What changes on arbitrary digraphs?

**Established theorem from literature.** [Dalmau and Opršal, LICS 2024](https://doi.org/10.1145/3661814.3662068), Example 3.3, already use two-colouring to reduce to a single nullary contradiction flag. Their Theorem 3.9 simulates gadgets up to homomorphic equivalence. Theorem 3.12 and Corollary 3.13 relate Datalog with union gadgets to consistency reductions. The broader class has its own theory. [Bodirsky and Starke, Theorem 3.1](https://doi.org/10.1007/s00224-026-10261-2) characterize the finite relational templates admitting a primitive positive construction in the one-arc digraph P₂ by solvability in symmetric linear arc monadic Datalog. The single-arc target therefore has an established role.

**Elementary deduction.** For a relational comparison use K₂ with both arcs between distinct vertices, and P₂ with one arc. A map into K₂ is a proper two-colouring of the underlying graph. Graphs of involutions form a special case. In K₂ any binary polymorphism commutes with simultaneous complementation. In P₂ minimum is a symmetric binary polymorphism. Thus the same swap test rules out a gadget K₂ → P₂ in the sense of a reduction of their CSPs (Dalmau and Opršal, Theorem 2.4). This argument is made again for the relational templates. It does not assume that an arbitrary change of instance encoding preserves gadgets.

To reproduce Example 3.3 start with each edge and its reverse. Close the relation under concatenation of three related pairs. The result records exactly the endpoints of odd walks. Each rule preserves odd length, and any odd walk of length at least three splits into lengths 1, 1 and the remaining odd length. A diagonal pair flags an odd closed walk. Its presence precludes a two-colouring. In its absence, parity of distance from a chosen root in each component supplies a colouring. Postprocess the flag into a loop or one arc exactly as above. This last step just chooses a fixed output. The fixed-point calculation here makes no log-space implementation claim.

For an involution with a fixed point there are zero colourings. Without fixed points there are two choices independently on each orbit, giving 2^(n/2) colourings. On the two-vertex one-arc input, for example, the original graph itself already maps to P₂. On a two-cycle it does not, although it still has two proper colourings. Keeping the input unchanged is a different test from applying the reduction.

### Independent check of the reduction

**Verified finite computation.** Every labelled digraph, including isolated vertices and loops, was tested through four vertices. The flag and the postprocessed decision agreed with direct enumeration of colourings in all 66,067 cases. The P₂ column counts maps existing on the **unchanged** input, one count per graph. The last columns check the original input restriction. These tests reproduce known techniques. They carry no priority claim.

| Vertices | Digraphs | Admit a map to K₂ | Admit a map to P₂ | Involutions | Fixed-point-free |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 2 | 1 | 1 | 1 | 0 |
| 2 | 16 | 4 | 3 | 2 | 1 |
| 3 | 512 | 37 | 13 | 4 | 0 |
| 4 | 65,536 | 829 | 87 | 10 | 3 |

Run the following block separately with Python 3.9 or later.

```python
"""Reproduce the reduction comparison in CN-005 with Python 3.9+.

Use no external data. Assert on the first disagreement. Run without -O.
The fixed point reproduces Dalmau & Opršal (LICS 2024), Example 3.3.
The directed graphs are relational instances, not arbitrary encodings.
"""
from itertools import product


def odd_pairs(edges):
    """Least relation containing both orientations, closed under triples."""
    rel = edges | {(y, x) for x, y in edges}
    while True:
        twice = {(x, z) for x, y in rel for u, z in rel if y == u}
        more = {(x, z) for x, y in twice for u, z in rel if y == u}
        if more <= rel:
            return rel
        rel |= more


def two_colourings(vertices, edges):
    return sum(all(c[x] != c[y] for x, y in edges)
               for c in product((0, 1), repeat=len(vertices)))


def points_to_arc(vertices, edges):
    return any(all((c[x], c[y]) == (0, 1) for x, y in edges)
               for c in product((0, 1), repeat=len(vertices)))


def row(n):
    vertices = range(n)
    pairs = list(product(vertices, repeat=2))
    yes = direct = involutions = free = 0
    for mask in range(1 << len(pairs)):
        edges = {e for i, e in enumerate(pairs) if mask & (1 << i)}
        count = two_colourings(vertices, edges)
        odd = odd_pairs(edges)
        bad = any((x, x) in odd for x in vertices)
        assert bad == (count == 0), (n, edges)
        # A fixed postprocessing of the nullary result into a P2 instance.
        output = {(0, 0)} if bad else {(0, 1)}
        assert points_to_arc(range(2), output) == bool(count)
        yes += bool(count)
        direct += points_to_arc(vertices, edges)
        # Exactly the graphs of total involutions, including the empty one.
        if len(edges) == n and len({x for x, y in edges}) == n:
            f = dict(edges)
            if all(f[f[x]] == x for x in vertices):
                involutions += 1
                fixed = sum(f[x] == x for x in vertices)
                free += fixed == 0
                assert count == (0 if fixed else 2 ** (n // 2))
    return n, 1 << len(pairs), yes, direct, involutions, free


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the checks execute.")
    print("vertices digraphs to_K2 to_P2 involutions free")
    for size in range(5):
        print(*row(size))
```

## What survives

The restricted comparison succeeds because arity maps, both sides of the promise and the cost of the concrete instance map survive. NR-001 quantifies over arbitrary verifier presentations. NR-002 allows complementation of an unmarked language category. Neither hypothesis describes these fixed templates. The example is also a warning for R-002. A deck of input-affine restrictions does not automatically provide natural maps on all minor operations.

**Proposed experiment.** For small directed multigraphs with fixed edge endpoints, compare the number of homomorphisms into the walk nerve with the count after parallel walks are merged. Check the hom-set bijection before merging and the yes/no equivalence afterwards. Preserve the chosen edge witnesses in the output.
