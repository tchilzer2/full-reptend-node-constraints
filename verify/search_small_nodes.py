"""Exhaustive search for small two-state nodes (manuscript Section 14.5).

Search range: zero offsets; planes are the full-reptend primes 11 < p < 400 (28 primes; 7 is excluded because
{7} alone already has exactly two Hit ticks); every roster of k = 2..K planes with joint period T <= 2,000,000.
Standard library only. Usage: python verify/search_small_nodes.py [K]   (default K = 4, about one minute;
K = 5 takes about two minutes more)
"""
import itertools, math, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structure_core import full_reptend, joint  # noqa: E402

K = int(sys.argv[1]) if len(sys.argv) > 1 else 4
P = [p for p in range(11, 400) if full_reptend(p)]
print(f"{len(P)} planes: {P}")
t0 = time.time()
for k in range(2, K + 1):
    found = []
    for R in itertools.combinations(P, k):
        T = math.lcm(*(p - 1 for p in R))
        if T <= 2_000_000 and len(joint(list(R))[0]) == 2:
            found.append((T, R))
    found.sort()
    print(f"k={k}: {len(found)} two-state rosters; " +
          ("; ".join(f"{list(R)} T={T:,}" for T, R in found[:8]) or "none") + f"  ({time.time() - t0:.0f} s)")
