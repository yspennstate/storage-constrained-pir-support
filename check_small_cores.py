"""Exhaust all possible small residual block systems after determinant pruning."""
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from functools import lru_cache


def has_counts(n, degree, weights, denominator):
    patterns = [p for p in product((0, 1), repeat=len(weights))
                if sum(w * b for w, b in zip(weights, p)) == denominator]
    @lru_cache(None)
    def possible(index, sites_left, deficits):
        if not sites_left:
            return not any(deficits)
        if index == len(patterns) or max(deficits) > sites_left:
            return False
        pattern = patterns[index]
        limit = min([sites_left] + [c for c, b in zip(deficits, pattern) if b])
        for count in range(limit + 1):
            after = tuple(c - count * b for c, b in zip(deficits, pattern))
            if possible(index + 1, sites_left - count, after):
                return True
        return False
    return possible(0, n, (degree,) * len(weights))


def audit(n, degree, limit):
    checked = 0
    for s in range(1, limit + 1):
        det_bound = isqrt((s + 1) ** (s + 1)) // 2 ** s
        step = degree // gcd(n, degree)
        for denominator in range(step, det_bound + 1, step):
            for nums in combinations_with_replacement(range(1, denominator + 1), s):
                if sum(nums) * degree != n * denominator:
                    continue
                checked += 1
                assert not has_counts(n, degree, nums, denominator), (n, degree, nums, denominator)
    print(f"({n},{degree}) has no design on at most {limit} blocks: "
          f"{checked} sorted numerator vectors after the determinant and total-weight tests.")


def construction(weights, row_types, k):
    n = len(row_types)
    assert sum(weights) == n
    stats = [0] * len(weights)
    for pattern in row_types:
        indices = [ord(c) - ord('A') for c in pattern]
        assert len(indices) == len(set(indices))
        assert sum(weights[i] for i in indices) == k
        for i in indices:
            stats[i] += 1
    assert stats == [k] * len(weights)
    print(f"({n},{k}) construction verified with weights {weights}.")


if __name__ == "__main__":
    for case in [(11, 5, 5), (12, 5, 5), (13, 6, 5), (17, 6, 6)]:
        audit(*case)
    construction((1, 1, 1, 2, 2, 4), ['CF']*3 + ['BF']*2 + ['BDE'] + ['ADE']*3 + ['ABCE','ABCD'], 5)
    construction((1, 1, 1, 3, 3, 4), ['DE']*5 + ['BCF','ACF','ABF']*2 + ['ABCE','ABCD'], 6)

