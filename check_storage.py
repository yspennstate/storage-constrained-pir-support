"""Construct the weighted subsets, check all incidences, and exhaust tiny supports."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product


def cyclic(n, k):
    return [(sum(1 << ((i + j) % n) for j in range(k)), 1) for i in range(n)]


def lift(n, c=1):
    """Return (bit mask, integer weight) for each subset. Total weight is n."""
    k = (n - c) // 2
    assert n == 2 * k + c and k > 0
    if n == 5 and c == 1:
        return [(3, 2), (12, 1), (20, 1), (24, 1)]
    if n < (7 if c == 1 else 3 * c + 6):
        return cyclic(n, k)
    specials = next(b for b in (c, c + 2) if ((n - b) // 2 - c) % 2 == 0)
    parent = (n - specials) // 2
    a = (parent - c) // 2
    old = lift(parent, c)
    groups = [(1 << parent) - 1, ((1 << parent) - 1) << parent]
    extra = [1 << i for i in range(2 * parent, n)]
    shared = sum(extra if specials == c else extra[:-1])
    rows = [(mask | (mask << parent) | shared, weight) for mask, weight in old]
    if specials == c:
        rows.extend((group, k - a) for group in groups)
    else:
        increments = [k - a, k - a]
        for i, point in enumerate(extra[:-1]):
            group_index = i % 2
            rows.append((groups[group_index] | point, 1))
            increments[group_index] -= 1
        rows.extend((group | extra[-1], w) for group, w in zip(groups, increments) if w)
    return rows


def design(d, k, offset):
    core = 2 * k + offset
    rows = lift(core, abs(offset))
    if offset < 0:
        rows = [(((1 << core) - 1) ^ block, w) for block, w in rows]
    for i in range(d - 2):
        rows.append((((1 << k) - 1) << (core + i * k), k))
    return rows


def verify(n, k, rows):
    assert len({mask for mask, _ in rows}) == len(rows)
    assert all(mask > 0 and mask.bit_length() <= n and mask.bit_count() == k and w > 0
               for mask, w in rows)
    assert sum(w for _, w in rows) == n
    loads = [0] * n
    for mask, w in rows:
        while mask:
            low = mask & -mask
            loads[low.bit_length() - 1] += w
            mask -= low
    assert loads == [k] * n


def square_solution(matrix):
    n = len(matrix)
    a = [list(map(Fraction, row)) + [Fraction(1)] for row in matrix]
    for i in range(n):
        pivot = next((r for r in range(i, n) if a[r][i]), None)
        if pivot is None:
            return None
        a[i], a[pivot] = a[pivot], a[i]
        scale = a[i][i]
        a[i] = [x / scale for x in a[i]]
        for j in range(n):
            if i != j:
                factor = a[j][i]
                a[j] = [x - factor * y for x, y in zip(a[j], a[i])]
    return tuple(row[-1] for row in a)


@lru_cache(None)
def weight_options(s):
    rows = list(product((0, 1), repeat=s))[1:]
    output = set()
    for selected in combinations(rows, s):
        weights = square_solution(selected)
        if weights and min(weights) > 0:
            output.add(tuple(sorted(weights)))
    return output


def feasible(n, k, weights):
    if sum(weights) * k != n:
        return False
    patterns = [p for p in product((0, 1), repeat=len(weights))
                if sum(w * bit for w, bit in zip(weights, p)) == 1]
    @lru_cache(None)
    def place(remaining, capacities):
        if remaining == 0:
            return not any(capacities)
        for p in patterns:
            after = tuple(c - bit for c, bit in zip(capacities, p))
            if all(0 <= c < remaining for c in after) and place(remaining - 1, after):
                return True
        return False
    return place(n, (k,) * len(weights))


def small_answer(n, k):
    q, r = divmod(n, k)
    if not r:
        return q
    if k == 2:
        return q + 2
    if k == 3:
        return q + 3
    return 5 if n == 5 else q + (0, 3, 2, 4)[r]


if __name__ == "__main__":
    tests = 0
    for k in range(2, 70):
        for c in range(1, min(k, 11)):
            for d in (2, 3, 5):
                for offset in (-c, c):
                    verify(d * k + offset, k, design(d, k, offset))
                    tests += 1
    print(f"{tests} lifted, complemented and extended designs checked block by block and vertex by vertex.")
    for n in (31, 63, 127, 255, 511, 1023):
        k = (n - 1) // 2
        out = design(2, k, 1)
        verify(n, k, out)
        baseline = 3 + (k + 1) // 2
        assert len(out) == 2 * (n + 1).bit_length() - 3
        print(f"n={n}, replication={k}: {len(out)} blocks, {(k-1)*len(out)} packets; "
              f"Corollary 3 gives {baseline} blocks, {(k-1)*baseline} packets.")
    cases = 0
    for k in (2, 3, 4):
        for n in range(k, 17):
            target = small_answer(n, k)
            found = next((s for s in range(1, 5)
                          if any(feasible(n, k, w) for w in weight_options(s))), None)
            assert found == (target if target <= 4 else None), (n, k, target, found)
            cases += 1
    print(f"Exact enumeration through four blocks checked {cases} small-replication optima "
          f"or their strict four-block lower bounds.")

