#!/usr/bin/env python3
"""Exact finite certificates for notes/matching-subrank-beyond-krenn-2026-10-02.md.

No numerical linear algebra or third-party dependencies. The universal
one-copy upper bound is a consequence of Krenn--Gu, not checked by this script.
"""

from collections import Counter
from itertools import combinations, product
from math import factorial


K6_SQUARE_WITNESS = (
    44, 114, 185, 103, 157, 174, 85,
    207, 61, 23, 170, 18, 92, 217,
)


def perfect_matchings(vertices):
    if not vertices:
        yield ()
        return
    a = vertices[0]
    for b in vertices[1:]:
        rest = tuple(v for v in vertices if v not in (a, b))
        for matching in perfect_matchings(rest):
            yield ((a, b),) + matching


def partner_word(matching, n):
    result = [None] * n
    for a, b in matching:
        result[a], result[b] = b, a
    return tuple(result)


def verify_k6_square():
    base = [partner_word(m, 6) for m in perfect_matchings(tuple(range(6)))]
    square = [tuple(zip(a, b)) for a, b in product(base, repeat=2)]
    assert len(base) == 15 and len(set(square)) == 225
    chosen = [square[i] for i in K6_SQUARE_WITNESS]
    allowed = [{w[v] for w in chosen} for v in range(6)]
    assert all(len(local) == 14 for local in allowed)

    # First verification: an induced matching in the six-partite support.
    surviving_indices = [
        i for i, w in enumerate(square)
        if all(w[v] in allowed[v] for v in range(6))
    ]
    assert set(surviving_indices) == set(K6_SQUARE_WITNESS)

    # Second verification: apply the six explicit local maps, accumulate
    # every output coefficient, and compare with the unit tensor I_14.
    maps = [{w[v]: i for i, w in enumerate(chosen)} for v in range(6)]
    output = Counter()
    for w in square:
        image = tuple(maps[v].get(w[v]) for v in range(6))
        if None not in image:
            output[image] += 1
    assert output == Counter({(i,) * 6: 1 for i in range(14)})

    # A one-copy I_2 restriction: two matchings whose union is a six-cycle.
    pair = [partner_word(((0, 1), (2, 3), (4, 5)), 6),
            partner_word(((0, 5), (1, 2), (3, 4)), 6)]
    keep = [{w[v] for w in pair} for v in range(6)]
    assert [w for w in base if all(w[v] in keep[v] for v in range(6))] == pair
    print("PASS: K6 incidence tensor square maps exactly to I_14 (225 terms checked)")
    print("Witness base-matching index pairs:", [divmod(i, 15) for i in K6_SQUARE_WITNESS])


def verify_prism():
    # Colors 0,1,2 = a,b,c; the extra matching has word 120120.
    edges = {
        (0, 1): 0, (3, 4): 0, (2, 5): 0,
        (1, 2): 1, (4, 5): 1, (0, 3): 1,
        (0, 2): 2, (3, 5): 2, (1, 4): 2,
    }
    support = []
    for matching in perfect_matchings(tuple(range(6))):
        if not all(edge in edges for edge in matching):
            continue
        word = [None] * 6
        for u, v in matching:
            word[u] = word[v] = edges[(u, v)]
        support.append(tuple(word))
    expected = [(i,) * 6 for i in range(3)] + [(1, 2, 0, 1, 2, 0)]
    assert set(support) == set(expected) and len(support) == 4

    exponents = ((-1, 0, -1), (0, 0, 1), (1, 0, 0),
                 (0, 0, 0), (0, 0, 0), (0, 0, 0))
    powers = {w: sum(exponents[v][w[v]] for v in range(6)) for w in support}
    assert powers == {**{(i,) * 6: 0 for i in range(3)}, expected[-1]: 2}

    for k, counts in ((3, (1, 1, 1)), (6, (2, 2, 2))):
        output = Counter()
        for layers in product(support, repeat=k):
            site_words = tuple(tuple(w[v] for w in layers) for v in range(6))
            if all(tuple(w.count(c) for c in range(3)) == counts for w in site_words):
                output[site_words] += 1
        type_class = [w for w in product(range(3), repeat=k)
                      if tuple(w.count(c) for c in range(3)) == counts]
        assert output == Counter({(w,) * 6: 1 for w in type_class})
        size = factorial(k)
        for count in counts:
            size //= factorial(count)
        assert len(output) == size
        print(f"PASS: prism power {k} maps exactly to I_{size}")
    print("PASS: fixed prism tensor degenerates to I_3 via explicit local Laurent maps")


def cycle_support(r, n=6):
    matchings = (
        tuple((i, i + 1) for i in range(0, n, 2)),
        tuple((i, (i + 1) % n) for i in range(1, n, 2)),
    )
    for branch, matching in enumerate(matchings):
        for indices in product(range(r), repeat=n // 2):
            word = [None] * n
            for (u, v), a in zip(matching, indices):
                word[u] = word[v] = (branch, a)
            yield tuple(word)


def verify_cycle_family():
    for r in range(1, 5):
        base = list(cycle_support(r))
        assert len(base) == 2 * r ** 3
        output = Counter()
        for left, right in product(base, repeat=2):
            image = []
            for (c, a), (d, b) in zip(left, right):
                if d != 1 - c or a != b:
                    break
                image.append(c * r + a)
            else:
                output[tuple(image)] += 1
        assert output == Counter({(i,) * 6: 1 for i in range(2 * r)})
        print(f"PASS: six-cycle family r={r}, tensor square maps exactly to I_{2*r}")


def verify_uniform_marginals():
    for n in (6, 8):
        support = [partner_word(m, n) for m in perfect_matchings(tuple(range(n)))]
        for v in range(n):
            diagonal = Counter(w[v] for w in support)
            assert set(diagonal) == set(range(n)) - {v}
            assert set(diagonal.values()) == {len(support) // (n - 1)}
            # Off-diagonal entries of the one-site reduced matrix vanish.
            rest = [w[:v] + w[v + 1:] for w in support]
            assert len(set(rest)) == len(rest)
        # Two distinct perfect matchings differ at at least four sites.
        assert all(sum(x != y for x, y in zip(a, b)) >= 4
                   for a, b in combinations(support, 2))
        print(f"PASS: K{n} incidence tensor has all marginals I/{n-1}")


if __name__ == "__main__":
    verify_k6_square()
    verify_prism()
    verify_cycle_family()
    verify_uniform_marginals()
    print("PASS: all finite certificates; universal statements require the note's proofs")
