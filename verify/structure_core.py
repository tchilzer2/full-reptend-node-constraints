"""Shared helpers: primality, full-reptend test, Hit phases, exact generalized-CRT joint ticks."""
import math


def factors(n):
    out, q = [], 2
    while q * q <= n:
        if n % q == 0:
            out.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def is_prime(n):
    return n > 1 and factors(n) == [n]


def full_reptend(p):
    return p > 5 and is_prime(p) and all(pow(10, (p - 1) // q, p) != 1 for q in factors(p - 1))


def hit_phases(p):
    r, out = 1, []
    for t in range(p - 1):
        if (p + r) % 3 == 0:
            out.append(t)
        r = 10 * r % p
    return out


def merge(a, m, b, n):
    g = math.gcd(m, n)
    if (b - a) % g:
        return None
    v = n // g
    k = 0 if v == 1 else ((b - a) // g * pow(m // g, -1, v)) % v
    return (a + m * k) % math.lcm(m, n)


def joint(primes):
    """Exact admissible ticks modulo T by repeated generalized-CRT merging (zero offsets)."""
    states, period = [0], 1
    for p in primes:
        n, g, buckets = p - 1, math.gcd(period, p - 1), {}
        for b in hit_phases(p):
            buckets.setdefault(b % g, []).append(b)
        states = sorted({merge(a, period, b, n) for a in states for b in buckets.get(a % g, [])})
        period = math.lcm(period, n)
        if not states:
            break
    return states, period


def divisors(n):
    ds = [1]
    for q in factors(n):
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        ds = [d * q ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def fmt(n):
    return " * ".join(f"{q}^{e}" if e > 1 else str(q) for q, e in
                      ((q, _val(n, q)) for q in factors(n)))


def _val(n, q):
    e = 0
    while n % q == 0:
        n //= q
        e += 1
    return e
