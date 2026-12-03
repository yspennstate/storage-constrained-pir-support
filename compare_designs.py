"""Compare the recursive designs at N = 2M +- 1 with the earlier construction d + M/2 + 1 (at d = 2).

Adding d - 2 disjoint blocks changes both counts by the same amount, so d = 2 decides every d.
"""
from math import ceil, log2

from check_storage import design, verify

LIMIT = 2000
worse = []
for k in range(3, LIMIT + 1):
    plus, minus = design(2, k, 1), design(2, k, -1)
    if k <= 200:  # check_storage.py checks the designs themselves; a spot check here
        verify(2 * k + 1, k, plus)
        verify(2 * k - 1, k, minus)
    if len(plus) >= 3 + ceil(k / 2) or len(minus) >= 3 + k // 2:
        worse.append(k)
print(f"replication numbers 3..{LIMIT} where the recursive design is not strictly smaller on both sides: {worse}")
print(f"strictly smaller on both sides for every M from {max(worse) + 1} to {LIMIT}")
# Beyond LIMIT the bound 4 log2(2M+1) of Theorem 1.3(b) is already below floor(M/2) + 3.
assert all(4 * log2(2 * k + 1) < k // 2 + 3 for k in range(LIMIT, 10 ** 6, 997))
print("for M > 2000 the bound 4 log2(2M+1) < floor(M/2) + 3 settles it")
