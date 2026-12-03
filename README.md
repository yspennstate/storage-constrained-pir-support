# Fewest storage subsets for capacity-achieving private information retrieval from storage-constrained servers

Yitzchak Shmalo, December 2026. Zenodo: https://doi.org/10.5281/zenodo.24778934

Zhu, Yan, Tang and Miao (IEEE Trans. Inf. Theory 67 (2021), 5370-5386, arXiv:2102.08058) showed that the least
sub-packetization of a capacity-achieving linear PIR scheme for N storage-constrained servers with replication
number M is (M-1) eta*(N,M), where eta*(N,M) is the least number of M-element sets of servers that can carry
positive weights giving every server the same total. They gave two constructions, within a known factor of the
optimum, and noted that the optimization problem defining eta* is hard to solve in general.

- When min(M, N-M) is at most 6, the constructions of Zhu, Yan, Tang and Miao (applied to (N,M), or to the
  complementary pair (N,N-M)) are optimal. The new part is the matching lower bound; four of the small cases are
  settled by an exact computer search.
- For fixed M, eta*(N+M,M) = eta*(N,M) + 1 once N >= 2M^2.
- For N = dM + 1 and N = dM - 1 there are designs with O(d + log M) sets. They use strictly fewer sets than the
  earlier d + M/2 + O(1) on both sides exactly when M >= 24.
- When gcd(N,M) = 1, eta*(N,M) >= (2 - o(1)) log M / log log M.

Files:

- `paper/main.tex`, `paper/main.pdf`: the paper.
- `check_small_cores.py`: the exact search of Section 5 and a check of the two constructions with six blocks
  (standard library only).
- `check_core_separation.py`: a second proof of the four computer-assisted cases by separating vectors. A linear
  program proposes each vector; the check itself is exact integer arithmetic. It needs scipy.
- `check_storage.py`: checks the designs of Section 6, counts their blocks for Table 1 and runs the brute-force
  check of the small cases. It needs Python 3.10 or later.
- `compare_designs.py`: compares the designs at N = 2M +- 1 with d + M/2 + 1 for M up to 2000.
- `compare_zytm.py`: counts the sets used by the two constructions of Zhu, Yan, Tang and Miao and compares them
  with the values of Theorem 1.1 for N < 200, M <= 6.
- `checks_output.txt`: the output of all five scripts, run from a clean copy of this repository.
- `SHA256SUMS`: checksums of the files above.

In the scripts, n is the number of servers N and k (or m) is the replication number M.

To run: `python check_small_cores.py`, and so on, with Python 3.10 or later; `check_core_separation.py` also needs
scipy.
