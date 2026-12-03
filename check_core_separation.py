"""Second proof of four nonexistence cases with exact separating inequalities."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, lcm
import warnings

from scipy.optimize import linprog


def separator(patterns, s):
    if not patterns:
        return (-1,) * s
    # A floating solver only proposes the witness. All uses below are exact.
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options")
        trial = linprog([0] * s,
                        A_ub=[[-x for x in p] for p in patterns] + [[1] * s],
                        b_ub=[0] * len(patterns) + [-1],
                        bounds=[(None, None)] * s, options={"threads": 1})
    assert trial.success
    vals = [F(float(x)).limit_denominator(10000) for x in trial.x]
    den = lcm(*(x.denominator for x in vals))
    return tuple(int(x * den) for x in vals)


if __name__ == "__main__":
    for n, k, cap in [(11, 5, 5), (12, 5, 5), (13, 6, 5), (17, 6, 6)]:
        count = magnitude = 0
        for s in range(1, cap + 1):
            for den in range(1, 1 + isqrt((s + 1) ** (s + 1)) // 2 ** s):
                if n * den % k:
                    continue
                patterns = list(product((0, 1), repeat=s))
                for w in combinations_with_replacement(range(1, den + 1), s):
                    if sum(w) * k != n * den:
                        continue
                    admissible = [p for p in patterns if sum(x*y for x,y in zip(w,p)) == den]
                    y = separator(admissible, s)
                    assert sum(y) < 0
                    assert all(sum(a*b for a,b in zip(y,p)) >= 0 for p in admissible)
                    count += 1
                    magnitude = max(magnitude, max(map(abs, y)))
        print(f"({n},{k}): {count} integer separating vectors verified. Largest absolute "
              f"coefficient {magnitude}; even fractional vertex multiplicities are excluded "
              f"at each candidate weight vector.")

