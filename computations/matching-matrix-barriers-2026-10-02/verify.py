#!/usr/bin/env python3
"""Exact finite checks for the matching-to-matrix-multiplication note.

The asymptotic conclusions additionally use Strassen's tight-tensor theorem
and the Christandl--Vrana--Zuiddam irreversibility theorem cited in the note.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import log

INTERNAL = ("internal",)


def matchings(vertices):
    if not vertices:
        yield ()
        return
    u = vertices[0]
    for v in vertices[1:]:
        rest = tuple(w for w in vertices if w not in (u, v))
        for tail in matchings(rest):
            yield ((u, v),) + tail


def source_support(edges, r):
    result = Counter()
    for matching in matchings(tuple(range(6))):
        if not all(e in edges for e in matching):
            continue
        for indices in product(range(r), repeat=3):
            word = [None] * 6
            for (u, v), a in zip(matching, indices):
                word[u], word[v] = (v, a), (u, a)
            result[tuple(word)] += 1
    return result


def compress(source, groups):
    """Project each internal Bell vector onto its index-zero coordinate."""
    result = Counter()
    for word, coefficient in source.items():
        image = []
        for u, v in groups:
            if word[u][0] == v:
                assert word[v] == (u, word[u][1])
                if word[u][1] != 0:
                    break
                image.append(INTERNAL)
            else:
                image.append(("external", word[u], word[v]))
        else:
            result[tuple(image)] += coefficient
    return result


def expand(compressed, groups, r):
    """Re-embed each internal coordinate as the full Bell vector."""
    result = Counter()
    for word, coefficient in compressed.items():
        inside = [i for i, x in enumerate(word) if x == INTERNAL]
        for values in product(range(r), repeat=len(inside)):
            assignment = dict(zip(inside, values))
            image = [None] * 6
            for i, (u, v) in enumerate(groups):
                if i in assignment:
                    a = assignment[i]
                    image[u], image[v] = (v, a), (u, a)
                else:
                    _, image[u], image[v] = word[i]
            result[tuple(image)] += coefficient
    return result


def local_edges(symbol, group):
    if symbol == INTERNAL:
        return ()
    return tuple(sorted((min(u, v), max(u, v), a)
                        for u, (v, a) in zip(group, symbol[1:])))


def audit_family(name, r):
    if name == "complete":
        groups = ((0, 1), (2, 3), (4, 5))
        edges = set(combinations(range(6), 2))
        q, triangle_count, source_terms = 2 * r * r, 8, 15 * r ** 3
    else:
        groups = ((0, 3), (1, 4), (2, 5))
        edges = {(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5),
                 (0, 3), (1, 4), (2, 5)}
        q, triangle_count, source_terms = r * r, 0, 4 * r ** 3
    owner = {v: i for i, pair in enumerate(groups) for v in pair}
    source = source_support(edges, r)
    assert len(source) == source_terms and set(source.values()) == {1}
    tensor = compress(source, groups)
    assert expand(tensor, groups, r) == source
    assert set(tensor.values()) == {1}
    assert len(tensor) == 1 + 3 * q + triangle_count * r ** 3

    triangles = defaultdict(set)
    pair_blocks = defaultdict(set)
    coordinate_blocks = [dict() for _ in range(3)]
    triangle_coordinates = defaultdict(lambda: [dict() for _ in range(3)])
    central = 0
    for word in tensor:
        inside = [i for i, symbol in enumerate(word) if symbol == INTERNAL]
        if len(inside) == 3:
            central += 1
            block = ("remainder",)
        elif len(inside) == 1:
            i = inside[0]
            j, k = [v for v in range(3) if v != i]
            ej, ek = local_edges(word[j], groups[j]), local_edges(word[k], groups[k])
            assert ej == ek
            assert all({owner[u], owner[v]} == {j, k} for u, v, _ in ej)
            pair_blocks[i].add(ej)
            block = ("remainder",)
        else:
            assert not inside
            all_edges = set(e for i in range(3) for e in local_edges(word[i], groups[i]))
            pattern = tuple(sorted((u, v) for u, v, _ in all_edges))
            edge_indices = {tuple(sorted((owner[u], owner[v]))): a
                            for u, v, a in all_edges}
            assert set(edge_indices) == {(0, 1), (0, 2), (1, 2)}
            triangles[pattern].add(tuple(edge_indices[p] for p in ((0, 1), (0, 2), (1, 2))))
            block = ("triangle", pattern)
            for i in range(3):
                incident = tuple(edge_indices[p] for p in ((0, 1), (0, 2), (1, 2)) if i in p)
                table = triangle_coordinates[pattern][i]
                assert word[i] not in table or table[word[i]] == incident
                table[word[i]] = incident
        for i, symbol in enumerate(word):
            assert symbol not in coordinate_blocks[i] or coordinate_blocks[i][symbol] == block
            coordinate_blocks[i][symbol] = block
    assert central == 1 and all(len(pair_blocks[i]) == q for i in range(3))
    assert len(triangles) == triangle_count
    assert all(indices == set(product(range(r), repeat=3)) for indices in triangles.values())
    assert all(len(table) == r * r and set(table.values()) == set(product(range(r), repeat=2))
               for local_tables in triangle_coordinates.values() for table in local_tables)

    # Every flattening row is nonzero; column supports of distinct rows
    # are disjoint. This is an exact full-rank certificate, without floats.
    expected_dimension = 2 * q + 1 + triangle_count * r * r
    symbols = [{w[i] for w in tensor} for i in range(3)]
    for i in range(3):
        columns = {}
        for word in tensor:
            col = word[:i] + word[i + 1:]
            assert col not in columns or columns[col] == word[i]
            columns[col] = word[i]
        assert len(symbols[i]) == expected_dimension

    # Explicit injective integer weights witnessing tightness.
    edge_index = {edge: i for i, edge in enumerate(sorted(edges))}
    weights = []
    for i in range(3):
        local = {}
        for symbol in symbols[i]:
            value = 0
            for u, v, a in local_edges(symbol, groups[i]):
                sign = 1 if owner[u] == i else -1
                value += sign * 5 ** (r * edge_index[(u, v)] + a)
            local[symbol] = value
        assert len(set(local.values())) == len(local)
        weights.append(local)
    assert all(sum(weights[i][word[i]] for i in range(3)) == 0 for word in tensor)

    # Rational entropy certificates: all prism parameters, and K6 at r=2.
    if name == "prism" or r == 2:
        noncentral = [w for w in tensor if w != (INTERNAL,) * 3]
        distribution = {w: Fraction(1, len(noncentral)) for w in noncentral}
        marginals = [defaultdict(Fraction) for _ in range(3)]
        for word, probability in distribution.items():
            for i, x in enumerate(word):
                marginals[i][x] += probability
        if name == "prism":
            target_product = Fraction(1, 27 * q * q)
            for marginal in marginals:
                assert marginal[INTERNAL] == Fraction(1, 3)
                assert all(p == Fraction(1, 3 * q) for x, p in marginal.items() if x != INTERNAL)
        else:
            target_product = Fraction(1, 44 ** 3)
        for word in tensor:
            probability_product = Fraction(1)
            for i, x in enumerate(word):
                probability_product *= marginals[i][x]
            assert probability_product >= target_product
            if word in distribution:
                assert probability_product == target_product
        assert all(Counter(m.values()) == Counter(marginals[0].values()) for m in marginals)

    print(f"PASS: {name} r={r}: {source_terms} source terms, "
          f"{len(tensor)} compressed terms, dimension {expected_dimension}, "
          f"{triangle_count} matrix-multiplication blocks, tight/full-rank/reconstruction")


def rational_rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for i in range(rank + 1, len(a)):
            scale = a[i][col]
            a[i] = [x - scale * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def audit_replica_counterexample():
    def epsilon(a, b, c):
        if len({a, b, c}) < 3:
            return 0
        return -1 if ((a > b) + (a > c) + (b > c)) % 2 else 1
    indices = list(product(range(3), repeat=2))
    def flatten(vector):
        return [[sum(coef * epsilon(a, b, c) * epsilon(d, e, f)
                     for (c, f), coef in vector.items()) for b, e in indices]
                for a, d in indices]
    product_matrix = flatten({(0, 0): 1})
    bell_matrix = flatten({(i, i): 1 for i in range(3)})
    assert rational_rank(product_matrix) == 4
    assert rational_rank(bell_matrix) == 9
    for row, (a, d) in enumerate(indices):
        for col, (b, e) in enumerate(indices):
            assert bell_matrix[row][col] == int(a == d and b == e) - int(a == e and b == d)
    # g = I + E_(4,0) + E_(8,0); its inverse changes the two plus signs to minus.
    g = [[int(i == j) + int(j == 0 and i in (4, 8)) for j in range(9)] for i in range(9)]
    inverse = [[int(i == j) - int(j == 0 and i in (4, 8)) for j in range(9)] for i in range(9)]
    assert all(sum(g[i][k] * inverse[k][j] for k in range(9)) == int(i == j)
               for i in range(9) for j in range(9))
    assert [g[i][0] for i in range(9)] == [int(a == b) for a, b in indices]
    print("PASS: an invertible joint local map changes the replica rank from 4 to 9")


if __name__ == "__main__":
    for family in ("complete", "prism"):
        for parameter in (1, 2, 3, 4):
            audit_family(family, parameter)
    audit_replica_counterexample()
    for r in (1, 2, 4, 8):
        prism_q = 3 * r ** (4 / 3)
        complete_q = 8 * r * r + 3 * (2 * r * r) ** (2 / 3)
        print(f"Numerical display only: r={r}, prism barrier="
              f"{2 * log(2*r*r+1) / log(prism_q):.12f}, complete barrier="
              f"{2 * log(12*r*r+1) / log(complete_q):.12f}")
    print("PASS: all exact finite checks; asymptotic theorems and general proofs are in the note")
