#!/usr/bin/env python3
"""Exact checks for the matching-incidence border investigation.

No numerical optimization or third-party packages. These checks support the
written all-size argument; they are not a finite proof of that argument.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import factorial
from random import Random


def perfect_matchings(vertices, edges):
    """Edges are distinct occurrences, given as a dict id -> endpoint pair."""
    vertices = frozenset(vertices)
    if not vertices:
        yield frozenset()
        return
    u = min(vertices)
    for edge_id, (a, b) in edges.items():
        if u not in (a, b):
            continue
        v = b if a == u else a
        if v in vertices:
            for tail in perfect_matchings(vertices - {u, v}, edges):
                yield tail | {edge_id}


def complete_graph(n):
    return dict(enumerate(combinations(range(n), 2)))


def partner_word(matching, edges, n):
    word = [-1] * n
    for edge_id in matching:
        u, v = edges[edge_id]
        word[u], word[v] = v, u
    return tuple(word)


def check_six_site_certificates():
    edges = complete_graph(6)
    matchings = list(perfect_matchings(range(6), edges))
    assert len(matchings) == 15
    counts = {}
    for r in (4, 5):
        count = 0
        for chosen in combinations(matchings, r):
            union = frozenset().union(*chosen)
            if len(union) != 3 * r:
                continue
            supported = [m for m in matchings if m <= union]
            # Their uniform average is exactly the chosen average. Thus, if
            # every chosen matching minimizes a weight, every supported one
            # does too. Extra supported matchings forbid the desired face.
            assert len(supported) == {4: 8, 5: 15}[r]
            for e in union:
                left = sum(Fraction(e in m, r) for m in chosen)
                right = sum(Fraction(e in m, len(supported)) for m in supported)
                assert left == right == Fraction(1, r)
            assert len(supported) > r
            count += 1
        counts[r] = count
    assert counts == {4: 30, 5: 6}
    print("K6: exact convex-average obstructions for all 30 four-matching and 6 five-matching families.")
    return edges, matchings


def check_exterior_covariants(edges, matchings):
    words = [partner_word(m, edges, 6) for m in matchings]
    outputs = {}
    for r in (3, 4, 5):
        result = Counter()
        families = 0
        for indices in combinations(range(len(words)), r):
            rows = [tuple(words[j][v] for j in indices) for v in range(6)]
            if any(len(set(row)) < r for row in rows):
                continue
            families += 1
            inversions = sum(
                row[i] > row[j]
                for row in rows for i in range(r) for j in range(i + 1, r)
            )
            result[tuple(tuple(sorted(row)) for row in rows)] += (-1) ** inversions
        result = {key: value * factorial(r) for key, value in result.items() if value}
        outputs[r] = result
        if r == 3:
            assert families == 80 and len(result) == 60
            assert set(result.values()) == {-6, 6}
        elif r == 4:
            assert families == 30 and len(result) == 15
            assert set(result.values()) == {-48}
            missing_words = set()
            for coordinates in result:
                missing = tuple(next(iter(set(range(6)) - {v} - set(coordinates[v]))) for v in range(6))
                missing_words.add(missing)
                # Ordered-basis Hodge signs multiply to +1 for each matching.
                assert sum(missing[v] - (missing[v] > v) for v in range(6)) % 2 == 0
            assert missing_words == set(words)
        else:
            assert families == 6 and len(result) == 1
            assert next(iter(result.values())) == -720
    print("Exterior test: degree-four covariant is nonzero (-48 times the dual incidence tensor); it cannot rule out I4.")


def check_reduced_matrices_and_flattening(edges, matchings):
    words = [partner_word(m, edges, 6) for m in matchings]
    for v in range(6):
        assert Counter(word[v] for word in words) == Counter({u: 3 for u in range(6) if u != v})
        # Off-diagonal reduced entries would require equal complementary words.
        assert len({word[:v] + word[v + 1:] for word in words}) == 15
    # The 01|2345 flattening has 13 nonzero rows with disjoint supports.
    rows = {}
    for word in words:
        rows.setdefault(word[:2], set()).add(word[2:])
    assert len(rows) == 13
    assert sum(map(len, rows.values())) == len(set().union(*rows.values())) == 15
    print("K6: every normalized one-site reduced matrix is I5/5; the 01|2345 flattening has rank 13.")


def expand_vertex(vertices, edges, colors, costs, minimum):
    """Triangle expansion, with an exact weight forcing one crossing edge."""
    v = max(vertices)
    incident = [e for e, endpoints in edges.items() if v in endpoints]
    assert len(incident) == 3 and {colors[e] for e in incident} == {0, 1, 2}
    fresh = tuple(range(max(vertices) + 1, max(vertices) + 4))
    penalty = 1 + sum(abs(c) for c in costs.values()) + abs(minimum)
    next_id = max(edges) + 1
    for e in incident:
        a, b = edges[e]
        other = b if a == v else a
        edges[e] = tuple(sorted((other, fresh[colors[e]])))
        costs[e] += penalty
    for color in range(3):
        endpoints = tuple(fresh[i] for i in range(3) if i != color)
        edges[next_id] = endpoints
        colors[next_id] = color
        costs[next_id] = 0
        next_id += 1
    vertices = (set(vertices) - {v}) | set(fresh)
    return vertices, minimum + penalty


def check_all_size_witnesses():
    edges = complete_graph(4)
    original = list(perfect_matchings(range(4), edges))
    colors = {edge: color for color, matching in enumerate(original) for edge in matching}
    costs = {e: 0 for e in edges}
    vertices, minimum = set(range(4)), 0
    records = []
    for n in range(4, 20, 2):
        assert len(vertices) == n
        all_matchings = list(perfect_matchings(vertices, edges))
        weights = {m: sum(costs[e] for e in m) for m in all_matchings}
        assert min(weights.values()) == minimum
        optimal = {m for m, weight in weights.items() if weight == minimum}
        expected = {frozenset(e for e in edges if colors[e] == color) for color in range(3)}
        assert optimal == expected and len(optimal) == 3
        for v in vertices:
            assert sorted(colors[e] for e, pair in edges.items() if v in pair) == [0, 1, 2]
        # The output after relabelling each incidence by its edge color has
        # exactly the three pure terms at the lowest Laurent degree.
        for m, weight in weights.items():
            word = tuple(next(colors[e] for e in m if v in edges[e]) for v in sorted(vertices))
            if weight == minimum:
                assert len(set(word)) == 1
            else:
                assert weight >= minimum + 1
        records.append((n, len(all_matchings)))
        if n < 18:
            vertices, minimum = expand_vertex(vertices, edges, colors, costs, minimum)
    print("Sharp three-term degenerations checked at (sites, number of matchings):", records)


def check_nonnegative_fidelity_gap():
    """Test the proof's certificate, then compute full outputs independently."""
    from itertools import product

    rng = Random(20261002)
    for n, d in ((4, 4), (4, 5), (6, 4), (6, 5)):
        edges = complete_graph(n)
        matchings = list(perfect_matchings(range(n), edges))
        p_count = len(matchings)
        source = {
            e: [[rng.randrange(1, 4) if i == j else rng.randrange(3)
                 for j in range(d)] for i in range(d)]
            for e in edges
        }

        def term(matching, word):
            value = 1
            for e in matching:
                u, v = edges[e]
                value *= source[e][word[u]][word[v]]
            return value

        pure = [sum(term(m, (c,) * n) for m in matchings) for c in range(d)]
        selected = [max(matchings, key=lambda m: term(m, (c,) * n)) for c in range(d)]
        p = [term(selected[c], (c,) * n) for c in range(d)]
        assert all(p[c] * p_count >= pure[c] for c in range(d))
        union = {}
        occurrence = {}
        for c, matching in enumerate(selected):
            for e in sorted(matching):
                index = len(union)
                union[index] = edges[e]
                occurrence[index] = (e, c)
        witness = None
        for candidate in perfect_matchings(range(n), union):
            counts = Counter(occurrence[e][1] for e in candidate)
            if len(counts) == 1:
                continue
            value = 1
            word = [-1] * n
            for occurrence_id in candidate:
                e, c = occurrence[occurrence_id]
                value *= source[e][c][c]
                u, v = edges[e]
                word[u] = word[v] = c
            product_bound = 1
            for c, count in counts.items():
                product_bound *= p[c] ** count
            # Exact replacement for comparing fractional powers of p_c.
            if value ** (n // 2) >= product_bound:
                assert value >= min(p)
                amplitude = sum(term(m, tuple(word)) for m in matchings)
                assert amplitude >= value
                witness = tuple(word)
                break
        assert witness is not None
        norm_squared = sum(
            sum(term(m, word) for m in matchings) ** 2
            for word in product(range(d), repeat=n)
        )
        denominator = d * (p_count ** 2 + 1)
        assert denominator * sum(pure) ** 2 <= d * (denominator - 1) * norm_squared
    assert 4 * (15 ** 2 + 1) == 904
    print("Nonnegative sources: exact extra-matching product certificates and full fidelity bounds verified for (n,d)=(4,4),(4,5),(6,4),(6,5).")


if __name__ == "__main__":
    edges, matchings = check_six_site_certificates()
    check_exterior_covariants(edges, matchings)
    check_reduced_matrices_and_flattening(edges, matchings)
    check_all_size_witnesses()
    check_nonnegative_fidelity_gap()
    print("All exact checks passed. Universal bounds rely on the written proofs, not this finite replay.")
