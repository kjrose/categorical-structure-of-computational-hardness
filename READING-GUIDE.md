# Reader's Guide

This is the entry point for a developing research programme. The guide is a living document; note identifiers below refer to planned work until corresponding files are published.

## The short version

The question is whether understanding the structure of computational transformations can tell us something substantive about hardness.

The immediate aim is not to solve P versus NP or prove a cryptographic assumption. It is to find a precise language in which well-chosen examples, obstructions and counterexamples can be expressed, then determine whether that language yields any mathematics we could not already obtain by treating each problem in isolation.

Start with the [README](README.md) and [roadmap](ROADMAP.md).

## Core reading path

1. **What are the morphisms?** Read Programme I of the roadmap. Start with ordinary polynomial-time many-one reductions before generalizing to search, probabilistic or oracle reductions. FND-001 and CN-001 will develop this foundation.
2. **What exactly is hard?** Read Programme II. Distinguish existence of preimages, efficient inversion in the worst case, and the success probability of an efficient adversary. FND-002 and CN-002 will make these distinctions precise.
3. **What can an invariant obstruct?** Read Programme IV. A property that is monotone under a specified class of maps may rule out a map in that class. What matters is whether the class includes the algorithms one wants to exclude.
4. **Where does logic enter?** Read Programme III for the finite-model-theoretic track and its relationship to definability and expressibility. FND-003 and CN-003 are planned.
5. **Does it survive contact with cryptography?** Read Programme V for proposed case studies. Begin with toy examples, known equivalences and ordinary security definitions before progressing to less understood assumptions.

## Optional detours

| If your background is mainly… | Where to start |
| --- | --- |
| Category theory | Programme I, then II; pay particular attention to asymptotics, uniformity and security games. |
| Complexity theory | Programmes I and IV; ask whether categorical structure adds information beyond the reduction preorder. |
| Cryptography | Programme II, then V and IV; check distributions, adversary models and exact reductions. |
| Model theory or logic | Programme III, then I and IV; check the relationship between definable and general efficient maps. |
| General mathematics | The forthcoming course notes CN-001–003 will provide background and worked examples. |

## How to read the research claims

A **working draft** is an argument to be checked, not a certified or peer-reviewed result. A research question is not a formal conjecture. An illustrative example is not an asymptotic lower bound. A result about a restricted morphism class is not necessarily a cryptographic hardness theorem.

The project welcomes rigorous criticism, particularly explicit counterexamples, prior literature, alternative formulations, and explanations of why an apparently promising approach fails. Such criticism can produce the next note rather than ending the discussion.

The related [Combinatorial Structure of Interacting Systems](https://github.com/kjrose/combinatorial-structure-of-interacting-systems) programme uses a similar approach: identify a structural hypothesis, test it, record the limits of inference, and pursue what survives.
