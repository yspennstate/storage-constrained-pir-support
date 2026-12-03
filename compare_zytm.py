"""Sets used by the two constructions of Zhu, Yan, Tang and Miao (arXiv:2102.08058, recursion (46) and Theorem 7), compared with Theorem 1.1."""
from math import gcd, ceil
from functools import lru_cache
import sys
sys.setrecursionlimit(100000)


@lru_cache(None)
def eta_g(n, m):  # (46), gcd(n, m) = 1
    if n == 1:
        return 1
    if n >= 2 * m:
        return 1 + eta_g(n - m, m)
    return 1 + eta_g(m, 2 * m - n)


def general(n, m):
    g = gcd(n, m)
    return eta_g(n // g, m // g)


def thm7(n, m):
    if m < 3:
        return None
    if n % m == 1 and n // m >= 2:
        return n // m + ceil(m / 2) + 1
    if n % m == m - 1 and (n + 1) // m >= 2:
        return (n + 1) // m + m // 2 + 1
    return None


C = {2: [0, 2], 3: [0, 3, 3], 4: [0, 3, 2, 4], 5: [0, 4, 4, 4, 4], 6: [0, 4, 3, 2, 3, 5]}
EXC = {(5, 4): 5, (6, 5): 6, (7, 6): 7}
gaps = []
for m in range(2, 7):
    for n in range(m, 200):
        q, r = divmod(n, m)
        ours = EXC.get((n, m), q + C[m][r])
        best = min(x for x in (general(n, m), thm7(n, m)) if x is not None)
        if best != ours:
            gaps.append((n, m, ours, general(n, m), thm7(n, m)))
print("pairs N<200, M<=6 where the best ZYTM construction differs from eta:", len(gaps))
for row in gaps[:40]:
    print(row)

print("general construction at (17,11):", general(17, 11), " Theorem 7 at (17,11):", thm7(17, 11), " best at (17,6):", min(general(17, 6), thm7(17, 6)))
