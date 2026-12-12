# Hadamard Matrices for Nine Open Orders

**Harshit Verma** (Yale University)

We give explicit real Hadamard matrices of orders
[3004](matrices/H3004.txt.gz), [4124](matrices/H4124.txt.gz),
[4892](matrices/H4892.txt.gz), [5132](matrices/H5132.txt.gz),
[5892](matrices/H5892.txt.gz), [6172](matrices/H6172.txt.gz),
[7132](matrices/H7132.txt.gz), [7180](matrices/H7180.txt.gz) and
[8860](matrices/H8860.txt.gz).
All nine appear in [Table 5 of Egan, Kotsireas, London and Ó Catháin](https://arxiv.org/html/2610.27175v2#S4.T5)
and were listed as unknown in the [Hadamard Matrix Explorer](https://www.math74.com/Hadamard/unknown)
(version 71, accessed 12 December 2026). The smallest order on that list was 3004.

For each order $n$, we provide the full matrix $H$ with entries $\pm 1$.
The accompanying [checker](verify.py) verifies $HH^{\mathsf{T}}=nI_n$ directly
from the entries using exact integer arithmetic. Across the nine matrices,
all 164,987,382 pairs of distinct rows have inner product zero.

## Verification

Run the following command from the repository root to check all nine matrices.
Python 3.10 or later is recommended. No external packages are required.

```sh
python3 verify.py
```

To check only order 3004, run `python3 verify.py 3004`.

Each file `matrices/H<n>.txt.gz` contains $n$ rows of $n$ ASCII signs.
The symbols `+` and `-` represent $+1$ and $-1$. Each row ends with a single
line feed, including the last row. The checker reads the compressed files directly.

Every row has squared norm $n$. Two rows that differ in $d$ positions have
inner product $n-2d$. The checker validates the dimensions and signs, then
tests $2d=n$ for every pair of distinct rows. It also checks the SHA-256
digest of each uncompressed file against the value recorded in `verify.py`.

## Citation and licenses

Harshit Verma (2026). *Hadamard Matrices for Nine Open Orders*. Version 1.0.
[GitHub release](https://github.com/harshit5674/hadamard-nine-orders/releases/tag/v1.0).

The nine matrices and this README are licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
The checker is distributed under the MIT License, included in [verify.py](verify.py).
