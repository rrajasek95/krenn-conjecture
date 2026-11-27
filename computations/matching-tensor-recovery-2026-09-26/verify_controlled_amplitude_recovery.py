#!/usr/bin/env python3
"""Independent scalar, gauge, response, and boundary audits of recovery."""

import argparse
import hashlib
import itertools
import json
from functools import lru_cache
from pathlib import Path

import controlled_amplitude_recovery as recovery
from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent


def scalar_moment(means, edges, w, t):
    """Separate recurrence removes the largest site, with exact rationals."""
    n = len(means)
    u = [fmpq(t)*fmpq(means[i][w[i]]) for i in range(n)]
    r = {(i, j): fmpq(block[w[i]][w[j]]) for (i, j), block in edges.items()}

    @lru_cache(None)
    def visit(mask):
        if mask == 0:
            return fmpq(1)
        i = mask.bit_length()-1
        rest = mask-(1 << i)
        result = u[i]*visit(rest)
        for j in range(i):
            if rest & (1 << j):
                result += r[j, i]*visit(rest-(1 << j))
        return result
    return visit((1 << n)-1)


def normalized_from_source(means, edges):
    alphas = [fmpq(mu[0]) for mu in means]
    bases_inv = [fmpq_mat([[1, 0, 0], [-fmpq(mu[1])/a, 1, 0],
                          [-fmpq(mu[2])/a, 0, 1]]) for mu, a in zip(means, alphas)]
    return {(i, j): ((bases_inv[i]*fmpq_mat(block)*bases_inv[j].transpose())
                     /(alphas[i]*alphas[j])).tolist()
            for (i, j), block in edges.items()}


def matching_layer(edges, w, k):
    """Enumerate k disjoint edges directly, with unit reference means."""
    outside = {i for i, a in enumerate(w) if a}
    total = fmpq(0)
    for matching in itertools.combinations(edges, k):
        used = [v for edge in matching for v in edge]
        if len(set(used)) != 2*k or not outside.issubset(used):
            continue
        value = fmpq(1)
        for i, j in matching:
            value *= edges[i, j][w[i]][w[j]]
        total += value
    return total


def independent_triple_matrix(n, outside, words):
    """Build coefficients by enumerating two-edge matchings with one B edge.

    B has oriented outside endpoint k, reference endpoint l. The other
    edge must join the two remaining outside sites. Unlike the inverse,
    this constructs the coefficient of P2 itself, then substitutes the
    row-sum relation to obtain the selected matrix.
    """
    keys = [(i, a, j) for i in range(n) for a in (1, 2)
            for j in range(n) if j != i]
    rows = []
    for w in words:
        sites = {i for i, a in enumerate(w) if a}
        row = []
        for k, a, l in keys:
            if k not in sites or w[k] != a:
                row.append(fmpq(0))
                continue
            i, j = sorted(sites-{k})
            coefficient = outside[i, j][w[i]-1][w[j]-1]
            # Sum A*b includes all l!=k; P2 includes precisely l outside sites.
            row.append(coefficient if l in sites else fmpq(0))
        rows.append(row)
    return fmpq_mat(rows)


def audit_example(example):
    n = example['sites']
    words = [tuple(w) for w in example['words']]
    assert len(set(words)) == example['probe_count'] == 4*n*n-2*n+1
    assert len(example['amplitudes']) == n//2+1
    available = set(words)
    for w in words:
        for i, a in enumerate(w):
            if a:
                subword = tuple(0 if j == i else v for j, v in enumerate(w))
                assert subword in available
    raw_edges = recovery.decode_edges(example['planted_edges'])
    checked = response_checks = 0
    sources = []
    for s, (means, data, saved) in enumerate(zip(example['planted_means'],
                                               example['data_sets'], example['recovered'])):
        result = recovery.reconstruct(n, words, example['amplitudes'], data['values'])
        assert result == saved
        sources.append(result['source'])
        result_means = [[fmpq(x) for x in row] for row in result['source']['means']]
        result_edges = recovery.decode_edges(result['source']['edges'])
        # Verify every reconstructed parameter against the planted source,
        # deriving the gauge from the output means, not the generator's helper.
        scales = [result_means[i][0]/fmpq(means[i][0]) for i in range(n)]
        product = fmpq(1)
        for scale in scales:
            product *= scale
        assert product == 1
        for i in range(n):
            assert result_means[i] == [scales[i]*x for x in means[i]]
        for i, j in raw_edges:
            assert result_edges[i, j] == [[scales[i]*scales[j]*x for x in row]
                                          for row in raw_edges[i, j]]
        for t, values in zip(example['amplitudes'], data['values']):
            for w, value in zip(words, values):
                assert scalar_moment(means, raw_edges, w, t) == value
                assert scalar_moment(result_means, result_edges, w, t) == value
                checked += 1

        normalized = normalized_from_source(means, raw_edges)
        assert normalized == recovery.decode_edges(saved['normalized_edges'])
        # Independent two-edge enumeration verifies both coefficient formulas.
        for w in words:
            sites = [i for i, a in enumerate(w) if a]
            if len(sites) == 3:
                rhs = fmpq(0)
                for k in sites:
                    i, j = sorted(set(sites)-{k})
                    mixed_sum = sum(recovery.oriented(normalized, k, l, w[k], 0)
                                    for l in range(n) if l not in sites)
                    rhs += normalized[i, j][w[i]][w[j]]*mixed_sum
                assert matching_layer(normalized, w, 2) == rhs
                response_checks += 1
            elif len(sites) == 2:
                i, j = sites
                rest = [k for k in range(n) if k not in sites]
                rhs = normalized[i, j][w[i]][w[j]]*sum(
                    normalized[k, l][0][0] for k, l in itertools.combinations(rest, 2))
                rhs += sum(recovery.oriented(normalized, i, k, w[i], 0)
                           *recovery.oriented(normalized, j, l, w[j], 0)
                           for k in rest for l in rest if k != l)
                assert matching_layer(normalized, w, 2) == rhs
                response_checks += 1
        outside = {e: [row[1:] for row in block[1:]] for e, block in normalized.items()}
        matrix = independent_triple_matrix(n, outside, recovery.triple_words(n))
        assert matrix.det() == fmpq(saved['mixed_determinant']) != 0
        print(f'n={n}, setting={s}: exact scalar and response audit passed', flush=True)

    aligned = recovery.align_mean_space(sources)
    assert aligned == example['aligned_mean_columns']
    first_mu = example['planted_means'][0]
    common_scale = [fmpq(sources[0]['means'][i][0])/first_mu[i][0] for i in range(n)]
    true_columns = [[common_scale[i]*x for i, row in enumerate(mu) for x in row]
                    for mu in example['planted_means']]
    for actual, expected in zip(aligned, true_columns):
        ratio = fmpq(actual[0])/expected[0]
        assert ratio and [fmpq(x) for x in actual] == [ratio*x for x in expected]
    joint = fmpq_mat([[fmpq(x) for x in row] for row in aligned]+true_columns)
    assert joint.rank() == example['mean_rank'] == 4
    sign_checks = 0
    if n % 2 == 0:
        negative = [[-x for x in row] for row in example['planted_means'][1]]
        for t, values in zip(example['amplitudes'], example['data_sets'][1]['values']):
            for w, value in zip(words, values):
                assert scalar_moment(negative, raw_edges, w, t) == value
                sign_checks += 1
    return {'sites': n, 'blind_recoveries': len(sources),
            'data_values_independently_checked_and_roundtripped': checked,
            'two_edge_coefficients_independently_enumerated': response_checks,
            'shared_mean_rank': 4, 'even_sign_ambiguity_checks': sign_checks}


def witness_audit():
    full_checks = []
    for n in range(4, 13):
        outside = {e: [[fmpq(1), fmpq(0)], [fmpq(0), fmpq(1)]]
                   for e in itertools.combinations(range(n), 2)}
        matrix = independent_triple_matrix(n, outside, recovery.triple_words(n))
        assert matrix.det() == 2**(2*n)
        assert matrix == recovery.mixed_system(n, outside, recovery.triple_words(n))[0]
        full_checks.append(n)
    for n in range(4, 101):
        q = n-1
        rows = [[int(j in pair) for j in range(q)]
                for pair in [(0, 1), (0, 2), (1, 2)]+[(0, j) for j in range(3, q)]]
        assert fmpq_mat(rows).det() == -2
    for n in range(4, 16):
        pairs = list(itertools.combinations(range(n), 2))
        values = {e: fmpq((i*i+3*i+1) % 17-8, i+1) for i, e in enumerate(pairs)}
        total = sum(values.values())
        g = {e: sum(x for f, x in values.items() if not set(e)&set(f)) for e in pairs}
        row_sums = [sum(x for e, x in g.items() if i in e) for i in range(n)]
        inverse = {(i, j): x+total-(row_sums[i]+row_sums[j])/(n-3)
                   for (i, j), x in g.items()}
        assert inverse == values
    return {'full_witness_determinants': full_checks, 'pair_sum_blocks_through_n': 100,
            'complement_inverse_orders': list(range(4, 16))}


def boundary_audit(certificate):
    failures = []
    for case in certificate['failed_attempts']:
        n = case['sites']
        try:
            recovery.build_example(n, case['seed'], edge_width=case['edge_width'])
        except ValueError as error:
            assert str(error) == case['error']
        else:
            raise AssertionError('Saved rejected source unexpectedly accepted.')
        s = int(case['error'].split(':')[0].split()[1])
        means, edges = recovery.source_fixture(n, case['seed'], edge_width=case['edge_width'])
        normalized = normalized_from_source(means[s], edges)
        outside = {e: [row[1:] for row in block[1:]] for e, block in normalized.items()}
        matrix = independent_triple_matrix(n, outside, recovery.triple_words(n))
        rank = matrix.rank()
        assert rank < matrix.ncols()
        failures.append({**case, 'failed_setting': s, 'matrix_rank': rank,
                         'matrix_dimension': matrix.ncols()})
    # Three sites have only layers P0 and P1: a nonzero kernel persists.
    means = [[1, 0, 0] for _ in range(3)]
    edges = {e: [[int(a == b) for b in range(3)] for a in range(3)]
             for e in itertools.combinations(range(3), 2)}
    alternative = {e: [list(row) for row in block] for e, block in edges.items()}
    alternative[0, 1][1][0] += 1
    alternative[0, 2][1][0] -= 1
    alternative[0, 1][0][0] += 2
    alternative[1, 2][0][0] -= 2
    assert alternative != edges
    for w in itertools.product(range(3), repeat=3):
        for t in (1, 2, 3):
            assert scalar_moment(means, edges, w, t) == scalar_moment(means, alternative, w, t)
    first = certificate['examples'][0]
    words = first['words']
    data = first['data_sets'][0]['values']
    rejection_checks = 0
    for amplitudes, test_data in [([1, -1, 2], data),
                                   ([1, 2, 3], [[0]*len(words) for _ in range(3)])]:
        try:
            recovery.reconstruct(4, words, amplitudes, test_data)
        except ValueError:
            rejection_checks += 1
    assert rejection_checks == 2
    return {'retained_singular_source_replays': failures,
            'three_site_distinct_sources_equal_scalar_data': 81,
            'invalid_amplitude_or_mean_chart_rejections': rejection_checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate', type=Path,
                        default=HERE/'controlled-amplitude-recovery-certificate.json')
    parser.add_argument('--output', type=Path,
                        default=HERE/'controlled-amplitude-recovery-audit.json')
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    results = [audit_example(example) for example in certificate['examples']]
    audit = {'schema': 1, 'certificate_sha256': hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
             'examples': results, 'witness': witness_audit(),
             'boundaries': boundary_audit(certificate), 'all_checks_passed': True,
             'scope': 'Exact finite audits support the separate all-orders written proof.'}
    args.output.write_text(json.dumps(audit, indent=2)+'\n')
    print('All controlled-amplitude recovery audits passed.', flush=True)


if __name__ == '__main__':
    main()
