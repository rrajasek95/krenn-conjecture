#!/usr/bin/env python3
"""Exact arithmetic checks of a direct Wick-to-matrix-multiplication route."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product


def moment(indices):
    value = 1
    for count in Counter(indices).values():
        if count % 2:
            return 0
        for j in range(1, count, 2):
            value *= j
    return value


def wick(x, y, z):
    return sum(a * b * c * moment((i, j, k, l, p, q))
               for (i, j), a in x.items()
               for (k, l), b in y.items()
               for (p, q), c in z.items())


def tr(x):
    return sum(value for (i, j), value in x.items() if i == j)


def tr2(x, y):
    return sum(value * y.get((j, i), 0) for (i, j), value in x.items())


def tr3(x, y, z):
    return sum(a * b * z.get((l, i), 0)
               for (i, j), a in x.items()
               for (k, l), b in y.items() if j == k)


def formula(x, y, z):
    return (tr(x) * tr(y) * tr(z)
            + 2 * (tr2(x, y) * tr(z) + tr2(x, z) * tr(y) + tr2(y, z) * tr(x))
            + 8 * tr3(x, y, z))


def symmetric_basis(r):
    return [{(i, j): 1, (j, i): 1}
            for i, j in combinations_with_replacement(range(r), 2)]


def check_wick_identity():
    count = 0
    for r in range(1, 7):
        basis = symmetric_basis(r)
        identity = {(i, i): 1 for i in range(r)}
        for x, y, z in product(basis, repeat=3):
            assert wick(x, y, z) == formula(x, y, z)
            count += 1
        for x, y in product(basis, repeat=2):
            assert wick(x, y, identity) == (r + 4) * (tr(x) * tr(y) + 2 * tr2(x, y))
    print(f"Wick identity: all {count} symmetric-basis triples checked for r=1,...,6; identity slices checked too.")


def matrix_embedding(s, role, i, j):
    # X in blocks 12, Y in blocks 23, Z in blocks 31.
    u, v = ((i, s + j), (s + i, 2 * s + j), (2 * s + i, j))[role]
    return {(u, v): 1, (v, u): 1}


def check_matrix_embedding():
    count = 0
    for s in (1, 2, 3):
        for i, j, k, l, p, q in product(range(s), repeat=6):
            x, y, z = (matrix_embedding(s, 0, i, j),
                       matrix_embedding(s, 1, k, l),
                       matrix_embedding(s, 2, p, q))
            expected = int(j == k and l == p and q == i)
            assert tr(x) == tr(y) == tr(z) == 0
            assert tr2(x, y) == tr2(y, z) == tr2(x, z) == 0
            assert tr3(x, y, z) == expected
            assert wick(x, y, z) == 8 * expected
            count += 1
    print(f"Matrix multiplication: all {count} coefficients of M1, M2, M3 recovered exactly from G3, G6, G9.")


def determinant(a):
    a = [[Fraction(x) for x in row] for row in a]
    result = Fraction(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            result = -result
        pivot_value = a[j][j]
        result *= pivot_value
        for i in range(j + 1, len(a)):
            ratio = a[i][j] / pivot_value
            for k in range(j + 1, len(a)):
                a[i][k] -= ratio * a[j][k]
            a[i][j] = 0
    return result


def check_cubature_obstruction():
    for r in range(1, 7):
        monomials = list(combinations_with_replacement(range(r), 3))
        gram = [[moment(a + b) for b in monomials] for a in monomials]
        expected_rank = r * (r + 1) * (r + 2) // 6
        assert len(gram) == expected_rank
        # Singleton parity blocks have determinant 6(r+4)2^(r-2).
        # Every three-distinct-indices parity block is the scalar one.
        block_determinant = Fraction(6 * (r + 4) * 2 ** r, 4)
        assert determinant(gram) == block_determinant ** r
    print("Rank-one Gaussian sampling obstruction: cubic-moment Gram matrices have exact rank binomial(r+2,3), r=1,...,6.")


if __name__ == "__main__":
    check_wick_identity()
    check_matrix_embedding()
    check_cubature_obstruction()
    print("All checks passed. No faster matrix multiplication algorithm or new rank bound is asserted.")
