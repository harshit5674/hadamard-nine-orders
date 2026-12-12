#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Harshit Verma
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Check the nine real Hadamard matrices using only the Python standard library."""

import argparse
import gzip
import hashlib
import sys
import zlib
from pathlib import Path


MATRICES = Path(__file__).resolve().parent / "matrices"
# SHA-256 of the uncompressed ASCII rows, including the LF after every row.
SHA256 = {
    3004: "b908185f5f19934b65ffc477010e02ee62dfd2bd1a49d08f35c204884061c804",
    4124: "633766612f2fbae63dd732b1d152623f1cf071ba4a337bcf0fa3d3ebd1bd0666",
    4892: "cb2da80b8b0d88e8b29ab3c047776aa06ec0c547cdf447952f8cb4fc5080aa8e",
    5132: "af89b9a8cbdfceb11cba6386245ca518dc8e16fa231c06f04cb806d2ce2a9c38",
    5892: "3af4d50070b3f627363e70fbf080da15a17401cff9115adfdf4030a3b44b5321",
    6172: "be31b5e4391c83228c6e0c9e44ac118ebb9053052dbe008c0ba4c208f9dce60f",
    7132: "40aafbb012bfe7f0dca392a87713302a42f388b4952d9e7c8e64f5a07eb4a579",
    7180: "d11325dd2630b9ee699206f6b907477877693c5cb9563bcadf36594b26a4ecd0",
    8860: "17097ef1bdea14aedaaf323929bdb64c721d0f23f0ee6470247039180b8e655d",
}


def verify(path, n):
    """Validate the file and check every unordered pair of distinct rows."""
    digest = hashlib.sha256()
    signs = bytes.maketrans(b"+-", b"10")
    rows = []
    with gzip.open(path, "rb") as data:
        for i in range(n):
            line = data.readline(n + 2)
            if len(line) != n + 1 or not line.endswith(b"\n"):
                raise ValueError(f"expected {n} entries and LF in row {i + 1}")
            if line.count(b"+") + line.count(b"-") != n:
                raise ValueError(f"invalid sign in row {i + 1}")
            digest.update(line)
            rows.append(int(line[:-1].translate(signs), 2))
        if data.read(1):
            raise ValueError(f"extra data after row {n}")

    # Each row has squared norm n. Two rows differing in d places have
    # inner product (n - d) - d. XOR marks precisely those d places.
    popcount = getattr(int, "bit_count", lambda x: bin(x).count("1"))
    pairs = 0
    for i, row in enumerate(rows):
        for j, other in enumerate(rows[:i]):
            d = popcount(row ^ other)
            if 2 * d != n:
                raise ValueError(f"rows {j + 1} and {i + 1} have inner product {n - 2*d}")
        pairs += i

    if digest.hexdigest() != SHA256[n]:
        raise ValueError("valid Hadamard matrix, but SHA-256 differs from this release")
    return pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="*", help="orders to check (default: all)")
    orders = parser.parse_args().orders or list(SHA256)
    if any(n not in SHA256 for n in orders):
        parser.error("available orders: " + ", ".join(map(str, SHA256)))

    total = 0
    for n in dict.fromkeys(orders):
        try:
            pairs = verify(MATRICES / f"H{n}.txt.gz", n)
        except (OSError, EOFError, zlib.error, ValueError) as error:
            sys.exit(f"FAIL  {n}  {error}")
        total += pairs
        print(f"PASS  {n}  {pairs:,} orthogonal row pairs  SHA-256 matched", flush=True)
    print(f"Verified {total:,} row pairs in total.")


if __name__ == "__main__":
    main()
