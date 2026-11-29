"""Evidence for Conjecture 14.3: no roster of 2 or 3 planes (plane 7 excluded) has exactly two admissible ticks.

Zero offsets, no limit on the joint period. Usage:
  python verify/check_small_rosters.py [PAIR_BOUND] [TRIPLE_BOUND]     (defaults 3000 and 1000)
Pairs use the standard library (about one second). Triples use NumPy if it is installed (about 8 s at 1000,
about 90 s at 1700; the manuscript quotes 1700), and fall back to the standard library (much slower) otherwise.
"""
import collections, itertools, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structure_core import full_reptend, hit_phases, joint  # noqa: E402

pair_bound = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
triple_bound = int(sys.argv[2]) if len(sys.argv) > 2 else 1000

# Pairs: N(p, q) = sum over classes c mod g = gcd(p-1, q-1) of A_c * B_c (generalized CRT).
P = [p for p in range(11, pair_bound) if full_reptend(p)]
H = {p: hit_phases(p) for p in P}
smallest, at, n = None, None, 0
for p, q in itertools.combinations(P, 2):
    g = math.gcd(p - 1, q - 1)
    A = collections.Counter(a % g for a in H[p])
    B = collections.Counter(b % g for b in H[q])
    N = sum(A[c] * B[c] for c in A)
    n += 1
    if smallest is None or N < smallest:
        smallest, at = N, (p, q)
print(f"Pairs: {n:,} pairs of the {len(P)} full-reptend primes 11 <= p < {pair_bound}; "
      f"smallest joint count {smallest} at {at}")
ok = smallest > 2

# Triples: merge the pair exactly, then count compatible Hit ticks of the third plane.
try:
    import numpy as np
except ImportError:
    np = None
Q = [p for p in range(11, triple_bound) if full_reptend(p)]
HQ = {p: hit_phases(p) for p in Q}
smallest3, low, n3 = None, [], 0
for i, p in enumerate(Q):
    for j in range(i + 1, len(Q)):
        q = Q[j]
        J, T = joint([p, q])
        Jn = np.array(J, dtype=np.int64) if np else None
        for r in Q[j + 1:]:
            g = math.gcd(T, r - 1)
            if np:
                B = np.bincount(np.array(HQ[r]) % g, minlength=g)
                N = int(B[Jn % g].sum())
            else:
                B = collections.Counter(b % g for b in HQ[r])
                N = sum(B[s % g] for s in J)
            n3 += 1
            if smallest3 is None or N < smallest3:
                smallest3 = N
            if N <= 4:
                low.append((p, q, r, N))
print(f"Triples: {n3:,} triples of the {len(Q)} full-reptend primes 11 <= p < {triple_bound}; "
      f"smallest joint count {smallest3}; triples with count <= 4: {low}")
ok &= smallest3 > 2
print("No 2- or 3-plane roster with exactly two admissible ticks in range:", "CONFIRMED" if ok else "COUNTEREXAMPLE FOUND")
sys.exit(0 if ok else 1)
