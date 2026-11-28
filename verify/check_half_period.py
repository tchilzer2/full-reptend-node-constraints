"""Check Theorem 2 (no singleton; the partner state sits at t + T/2) on every recorded node and clock.

For each node with exactly two admissible ticks t1 < t2 and joint period T, Theorem 2 predicts t2 - t1 = T/2
and that the class words differ in at least one plane. This script checks both against the certificates.
Usage: python check_half_period.py [path to certificates folder]
"""
import json, sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "certificates"
ok = True
three = json.loads((root / "Three-Node-Verification.json").read_text(encoding="utf-8"))
seven = json.loads((root / "Seven-Plane-Verification.json").read_text(encoding="utf-8"))

def check(name, T, ticks, words=None):
    global ok
    t1, t2 = sorted(ticks)
    half = (t2 - t1) * 2 == T
    differ = words is None or words[0] != words[1]
    ok &= half and differ
    print(f"{name:<22} T={T:<15,} ticks={t1:,} / {t2:,}  t2-t1 = T/2: {half}  class words differ: {differ}")

for name, n in three["nodes"].items():
    check(name, n["period"], [r["tick"] for r in n["rows"]], [r["bits"] for r in n["rows"]])
for name, c in three["three_node_clocks"].items():
    check(f"coupled {name}", c["aligned"]["period"], [s["tick"] for s in c["aligned"]["states"]])
for name, n in seven["seven_builds"].items():
    check(f"seven {name}", n["period"], [r["tick"] for r in n["rows"]], [r["bits"] for r in n["rows"]])
c = seven["shared_seven_clocks"]
check("coupled sevens", c["period"], [r["tick"] for r in c["rows"]])
print("ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
