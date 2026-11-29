"""Checks for manuscript Section 14 (structure of the recorded nodes and open problems).

Standard library only. Usage: python verify/check_structure.py [path to certificates folder]
Prints every number quoted in Section 14 and exits non-zero if any assertion fails.

  A. Digit form of the Hit and the class bit (Proposition 14.1), every tick of every full-reptend prime < 3000.
  B. Per-plane Hit counts (Proposition 14.2).
  C. Joint counts against the independence estimate T * prod(h_p / (p-1)).
  D. Every plane's p-1 divides T; the full-reptend primes whose p-1 divides T; which can be added.
  E. Minimal resolution: removing each plane in turn.
"""
import json, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "certificates"
three = json.loads((root / "Three-Node-Verification.json").read_text(encoding="utf-8"))


from structure_core import factors, is_prime, full_reptend, hit_phases, merge, joint, divisors, fmt  # noqa: E402


ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)


# A. digit form -----------------------------------------------------------------------------------------------------
primes_A = [p for p in range(7, 3000) if full_reptend(p)]
ticks_checked = 0
for p in primes_A:
    r, prefix_sum = 1, 0
    for t in range(1, p):
        d, r = divmod(10 * r, p)          # d = t-th digit of 1/p, r = 10^t mod p
        prefix_sum += d
        hit = (p + r) % 3 == 0
        check(hit == (prefix_sum % 3 == (p + 1) % 3), f"digit-form Hit p={p} t={t}")
        if hit:
            check(((p + r) % 6 == 0) == (d % 2 == 1), f"digit-form class p={p} t={t}")
        ticks_checked += 1
print(f"A. Digit form: {len(primes_A)} full-reptend primes below 3000, {ticks_checked:,} ticks; "
      f"Hit <=> prefix digit sum = p+1 (mod 3), class bit <=> t-th digit odd: {'all hold' if ok else 'FAIL'}")
r, s, row = 1, 0, []
for t in range(1, 7):
    d, r = divmod(10 * r, 7)
    s += d
    row.append((t, d, s, (7 + r) % 3 == 0))
print("   1/7:", ", ".join(f"t={t} digit {d} sum {s}{' HIT' if h else ''}" for t, d, s, h in row))

# B. per-plane counts -----------------------------------------------------------------------------------------------
for p in primes_A:
    h = len(hit_phases(p))
    check(h == ((p - 1) // 3 if p % 3 == 1 else (p + 1) // 3), f"per-plane count p={p}")
print(f"B. Per-plane Hit count (p-1)/3 or (p+1)/3: holds for all {len(primes_A)} primes. "
      f"p=7 is the only one with 2 Hits: {[p for p in primes_A if len(hit_phases(p)) == 2]}")

# C. joint counts vs independence -----------------------------------------------------------------------------------
rosters = {"six-plane (T=15,120)": [7, 19, 109, 17, 29, 61],
           "seven-plane 7-based": [7, 19, 109, 17, 29, 97, 379]}
rosters.update({k: v["primes"] for k, v in three["nodes"].items()})
print("C. Joint counts (zero offsets) vs independence estimate T * prod(h_p/(p-1)):")
print(f"   {'roster':<22}{'k':>3}{'T':>14}{'independence':>14}{'observed':>10}")
for name, R in rosters.items():
    states, T = joint(R)
    indep = T * math.prod(len(hit_phases(p)) / (p - 1) for p in R)
    print(f"   {name:<22}{len(R):>3}{T:>14,}{indep:>14.2f}{len(states):>10}")
    if name in three["nodes"]:
        check(states == [r["tick"] for r in three["nodes"][name]["rows"]], f"certificate ticks {name}")

# D. divisibility structure -----------------------------------------------------------------------------------------
print("D. Every plane's p-1 divides T, and T is smooth:")
cand = {}
for name in ("7core", "17core", "23core"):
    R = three["nodes"][name]["primes"]
    T = math.lcm(*(p - 1 for p in R))
    cand[name] = [d + 1 for d in divisors(T) if full_reptend(d + 1)]
    check(set(R) <= set(cand[name]), f"core inside candidate list {name}")
    print(f"   {name}: T = {T:,} = {fmt(T)}; full-reptend primes with p-1 | T: {len(cand[name])}")
    print(f"      {cand[name]}")

R7 = three["nodes"]["7core"]["primes"]
base, T7 = joint(R7)
extras = [p for p in cand["7core"] if p not in R7]
keep, kill = [], []
for p in extras:
    s, T = joint(R7 + [p])
    check(T == T7, "period unchanged")
    (keep if s == base else kill).append(p)
    check(s == base or s == [], f"add {p}")
s17, _ = joint(R7 + keep)
sall, _ = joint(cand["7core"])
print(f"   7core + each other candidate: keeps ticks {base} for {keep}; empties for {kill}")
print(f"   7core + all {len(keep)} compatible extras ({len(R7) + len(keep)} planes): ticks {s17}")
print(f"   all {len(cand['7core'])} candidates together: {len(sall)} admissible ticks")
check(s17 == base and sall == [], "17-plane node / all-candidates")

# E. minimal resolution ---------------------------------------------------------------------------------------------
print("E. Remove each plane in turn (a roster is minimally resolving if every removal leaves more than 2 states):")
for name in ("seven-plane 7-based", "7core", "17core", "23core"):
    R = rosters[name]
    counts = {p: len(joint([q for q in R if q != p])[0]) for p in R}
    redundant = [p for p, c in counts.items() if c == 2]
    print(f"   {name}: " + ", ".join(f"-{p}:{c}" for p, c in counts.items()))
    print(f"      minimally resolving: {not redundant}; planes removable without losing the 2-state property: {redundant}")
R6 = [7, 19, 109, 17, 29, 379]
print(f"   (7,19,109,17,29,379) alone: {len(joint(R6)[0])} states, T = {joint(R6)[1]:,}")


def minimal(R):
    return len(joint(R)[0]) == 2 and all(len(joint([q for q in R if q != p])[0]) > 2 for p in R)


print("   Greedy reduction of each core (drop the first plane whose removal keeps 2 states, repeat):")
reduced = {}
for name in ("7core", "17core", "23core"):
    R = list(three["nodes"][name]["primes"])
    while True:
        for p in R:
            S = [q for q in R if q != p]
            if len(joint(S)[0]) == 2:
                R = S
                break
        else:
            break
    reduced[name] = R
    check(minimal(R), f"greedy minimal {name}")
    print(f"      {name} -> {R} ({len(R)} planes, T = {math.lcm(*(p - 1 for p in R)):,}), minimally resolving")
R4 = [17, 19, 97, 193]
s4, T4 = joint(R4)
check(len(s4) == 2 and minimal(R4), "four-plane node")
print(f"   Four-plane node {R4}: T = {T4}, ticks {s4}, minimally resolving: {minimal(R4)}")
print("   (verify/search_small_nodes.py shows no 2- or 3-plane two-state node in its search range)")

print("ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
