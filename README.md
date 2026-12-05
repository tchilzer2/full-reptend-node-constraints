# Full-reptend prime planes and two-state node constraints

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24639104.svg)](https://doi.org/10.5281/zenodo.24639104)

**Thomas Michael Chilzer Jr.**, independent researcher · tchilzer2@gmail.com · research manuscript, not peer
reviewed · November 2026

This repository records a small, exactly checkable piece of elementary number theory: how phase constraints
from the decimal reciprocal orbits of full-reptend primes combine under the generalized Chinese remainder
theorem, and a symmetry theorem that limits what such combinations can achieve. The manuscript states which parts
are classical (Midy-type complementary-half identities) and which parts are the candidate contribution (the
particular filter, the linking constructions, and the limits).

Companion work applying the same arithmetic (integer-period clocks, CRT composition, primitive-root orbits) to
transformer position encodings, with pre-registered benchmarks:
**[integer-period-position-encodings](https://github.com/tchilzer2/integer-period-position-encodings)**.

## The objects, briefly

For a prime p > 5 with 10 of multiplicative order p − 1 (full reptend in base 10), let
r(p, t) = 10^t mod p, the remainder after t steps of long division of 1/p. Call s = p + r the *reading*.
A **Hit** at tick t is the event 3 | s; on a Hit the **class bit** is 1 if 6 | s, else 0.
A **node** is a set of such primes; its admissible ticks are those where every plane is a Hit, taken modulo
T = lcm(p − 1). Admissible phase sets of individual planes are merged exactly by the generalized CRT, so a node
can be enumerated without iterating over its (often astronomically large) joint period.

## Main results

| Statement | Status |
|---|---|
| **Theorem 2 (no singleton).** For any nonempty node of full-reptend primes, with any fixed offsets, every admissible tick t has a distinct admissible partner t + T/2 whose class word differs in at least one plane. So a node filtered by Hits alone can never have exactly one state; two is the attainable minimum. | Proof in the manuscript (half-turn: 10^((p−1)/2) ≡ −1, and readings p + r and 2p − r sum to 3p). |
| Specific two-state nodes of 7, 11 and 14 planes (e.g. the 11-plane roster 7, 19, 109, 17, 29, 61, 97, 379, 3137, 7057, 1153 with period 846,720 and admissible ticks 107,297 and 530,657). | Finite computational certificates in `certificates/`, independently re-derived by `verify/verify_nodes.py`. |
| Coupling three 11-plane nodes at whole-node offsets (0, 52,040, 1,835) leaves exactly 2 of the 8 combinations admissible (period 15,926,803,200); with zero offsets, none. The 14-plane extensions behave the same at period 1,019,315,404,800. | Certificate plus independent CRT re-derivation. |
| Additive remainders (n mod p) do **not** inherit the two-state constraint: an 11-prime additive Hit system realizes all 2^11 class combinations. | Short argument in the manuscript, §11. |
| **Digit form (§14.1).** Tick t is a Hit exactly when the sum of the first t digits of 1/p is congruent to p+1 mod 3; on a Hit the class bit is 1 exactly when the t-th digit is odd. This is how 3, 6 and 9 enter: as base-10 congruences. | Short proof; checked on all 255,602 ticks of the full-reptend primes below 3,000. |
| **Divisibility structure (§14.4).** In all three 11-plane cores every p−1 divides T, and T is smooth. At a fixed period a node can only use full-reptend primes with (p−1) dividing T (22 of them for the 7-based core); 6 more can be added to the 7-based core, giving a 17-plane two-state node at the same period. A larger node needs a larger period. | Exact computation, `verify/check_structure.py`. |
| **Minimal two-state rosters (§14.5).** None of the recorded cores is minimal: some planes can be removed without losing the two-state property. The smallest two-state node found without plane 7 has 4 planes: (17, 19, 97, 193), period 576, ticks 204 and 492. None with 2 or 3 planes exists in range: every pair below 3,000 has at least 8 states, and every triple below 1,700 at least 4 (no limit on the period). | Exact computation, `verify/search_small_nodes.py`, `verify/check_small_rosters.py`. |
| **Conjecture 14.3.** No roster of 2 or 3 planes other than {7} has exactly two states, so 4 planes is the minimum. | Open. Verified in the ranges above. §14.5 explains where a general proof is hard (a mixed exponential-sum bound). |
| Joint counts are far below what independent planes would give (e.g. 2 observed vs 70.9 expected for the 17-based core). | Measured (§14.3); the mechanism is open. |
| Uniqueness of these rosters among all primes or all designs. | **Not** established. Searches are bounded and depend on the filter. |

Every recorded construction satisfies Theorem 2's prediction exactly: in all 12 nodes and coupled clocks, the
two admissible ticks differ by precisely T/2 (`verify/check_half_period.py`).

## Verify it yourself (Python 3, standard library only)

```
python verify/verify_nodes.py certificates/Three-Node-Verification.json   # primality, full-reptend order, exhaustive CRT merge
python verify/check_half_period.py                                         # Theorem 2 on all recorded nodes
python verify/check_structure.py                                           # every number in manuscript Section 14
python verify/search_small_nodes.py                                        # smallest two-state nodes (about 1 minute)
python verify/check_small_rosters.py 3000 1700                             # Conjecture 14.3 evidence (NumPy speeds up triples)
```
`verify/expected_output_verify_nodes.json` is the output from the run when this repository was compiled.

## Contents

- `manuscript/rotational-planes-and-node-constraints.md`: definitions, proofs, exact rosters, offsets, search
  scope, accumulation versus rotation, earlier work and limitations. Section 14 adds the structure of the recorded nodes,
  a table relating each statement to earlier work, and open problems.
- `manuscript/compression-evidence-and-attribution.md`: an attempt to use these constraints for
  lossless compression, **including its negative results**. A deterministic codec reached 31.29% of enwik9, but the
  audit shows that came from ordinary causal byte-history reuse, not from the node constraints. Node-specific gains
  were small or vanished against matched controls. The record is kept because negative results with their controls
  are useful.
- `certificates/`: machine-readable construction records. `verify/`: independent checkers.

## Earlier work

Periodic decimals and complementary half-blocks are classical: J. Lewittes, *Midy's Theorem for Periodic
Decimals* (2006), [arXiv:math/0605182](https://arxiv.org/abs/math/0605182); J. H. Castillo, G. García-Pulgarín,
J. M. Velásquez-Soto, *Structure of associated sets to Midy's property* (2011),
[arXiv:1110.3308](https://arxiv.org/abs/1110.3308). Ranking a constrained set is enumerative coding:
T. M. Cover, *Enumerative Source Encoding*, IEEE Trans. Inf. Theory 19(1), 1973. No novelty or priority is
claimed beyond what a specialist reader confirms. Pointers to related constructions are welcome.

## Open questions

Section 14.7 of the manuscript lists these precisely:

- Why are the joint counts so far below the independence estimate?
- Conjecture 14.3: is 4 planes the minimum for a two-state node (other than {7})? A proof for pairs with q − 1 = 2(p − 1) would be a first step.
- Why does the 7-based family appear to need more planes than the 17-based family (8 vs 5 after reduction)?
- Which candidate planes with (p−1) dividing T are compatible with a given core?
- A structural characterization of the exceptional equal-2-adic-valuation pairs (e.g. why (7, 19) is the only
  always-mixed zero-offset pair among the first 1,001 full-reptend primes).
- Provably efficient construction of sparse compatible node alphabets.
- Whether these families coincide with a known classification of modular constraint systems.

## Earlier material

An earlier repository, [ls7-nos-1-7-framework](https://github.com/tchilzer2/ls7-nos-1-7-framework), contains the
exploratory writing from which this work grew. It mixes arithmetic with interpretive and speculative material that
is **not** supported by the results here, and it is archived. This repository supersedes it.

## AI assistance

AI systems were used throughout: computational exploration, code, verification scripts, synthesis and drafting of
these documents (earlier stages used several assistants, including Google Gemini, xAI Grok, Microsoft Copilot and
Anthropic Claude; the current manuscripts and this repository were prepared with Anthropic's Claude). The research programme, the plane/node constructions and the
direction of the work are the author's. AI assistance does not substitute for independent review of the proofs
and code, which is invited.

## Citation

```
Chilzer, T. M., Jr. (2026). Full-reptend prime planes and two-state node constraints.
Research manuscript and computational certificates. https://github.com/tchilzer2/full-reptend-node-constraints
```

License: text CC BY 4.0; code MIT (see `LICENSE`).

## Home

The home of this work is the **Chilzer Quantum Lab** at <https://quantum.chilzer.com>: every part of the lab, the Library of DOIs, the Chilzer QPU Doctor and the Board. Also: <https://chilzer.com> · Hugging Face <https://huggingface.co/LightSoldier7> · GitHub <https://github.com/tchilzer2>
