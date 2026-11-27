#!/usr/bin/env python3
"""Exact compressed recovery with known mean-only amplitude control.

Extra data model: F(t*mu,R), with R fixed as t varies. This is not
reconstruction from compressed measurements of one fixed tensor.
The inverse takes only the scalar data, their words, and amplitudes.
"""

import argparse
import hashlib
import itertools
import json
import random
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent


def word(n, entries=()):
    out = [0] * n
    for i, a in entries:
        out[i] = a
    return tuple(out)


def triple_words(n):
    """Triangle plus star on the neighbors of each distinguished site."""
    out = []
    for k in range(n):
        others = [i for i in range(n) if i != k]
        pairs = [(others[0], others[1]), (others[0], others[2]),
                 (others[1], others[2])]
        pairs += [(others[0], j) for j in others[3:]]
        for a in (1, 2):
            for i, j in pairs:
                out.append(word(n, [(k, a), (i, 3-a), (j, 3-a)]))
    return out


def probe_words(n):
    if n < 4:
        raise ValueError('This recovery chart requires n >= 4.')
    out = [word(n)]
    out += [word(n, [(i, a)]) for i in range(n) for a in (1, 2)]
    out += [word(n, [(i, a), (j, b)])
            for i, j in itertools.combinations(range(n), 2)
            for a, b in itertools.product((1, 2), repeat=2)]
    out += triple_words(n)
    assert len(out) == len(set(out)) == 4*n*n - 2*n + 1
    return out


def forward_data(means, edges, words, amplitudes):
    """Integer source-to-data simulator: subset DP, no full tensor.

    The inverse is polynomial in n; this simulator still uses subset DP.
    Python integers certify a uniform bound before any int64 products.
    """
    n = len(means)
    amax = max(abs(t) for t in amplitudes)
    umax = amax * max(abs(x) for row in means for x in row)
    rmax = max(abs(x) for block in edges.values() for row in block for x in row)
    majorants = [1, umax]
    for k in range(2, n+1):
        majorants.append(umax*majorants[-1] + (k-1)*rmax*majorants[-2])
    if max(majorants) >= 2**63:
        raise ValueError('Integer simulation bound exceeds int64.')
    words_array = np.asarray(words, dtype=np.int64)
    monomers = np.column_stack([np.asarray(means[i])[words_array[:, i]]
                               for i in range(n)])
    pairs = {(i, j): np.asarray(block)[words_array[:, i], words_array[:, j]]
             for (i, j), block in edges.items()}
    data = []
    for t in amplitudes:
        @lru_cache(None)
        def moment(mask, amplitude=t):
            if not mask:
                return np.ones(len(words), dtype=np.int64)
            i = (mask & -mask).bit_length() - 1
            rest = mask ^ (1 << i)
            value = amplitude*monomers[:, i]*moment(rest)
            for j in range(i+1, n):
                if rest & (1 << j):
                    value = value + pairs[i, j]*moment(rest ^ (1 << j))
            return value
        data.append([int(x) for x in moment((1 << n)-1)])
    return data, max(majorants)


def oriented(blocks, i, j, a, b):
    return blocks[i, j][a][b] if i < j else blocks[j, i][b][a]


def mixed_system(n, outside, triples):
    keys = [(i, a, j) for i in range(n) for a in (1, 2)
            for j in range(n) if i != j]
    index = {key: col for col, key in enumerate(keys)}
    rows = []
    for w in triples:
        sites = [i for i, a in enumerate(w) if a]
        row = [fmpq(0)] * len(keys)
        for k in sites:
            i, j = [v for v in sites if v != k]
            coefficient = oriented(outside, i, j, w[i]-1, w[j]-1)
            row[index[k, w[k], i]] += coefficient
            row[index[k, w[k], j]] += coefficient
        rows.append(row)
    return fmpq_mat(rows), keys


def encode_edges(edges):
    return {f'{i},{j}': [[str(x) for x in row] for row in block]
            for (i, j), block in edges.items()}


def decode_edges(edges):
    return {tuple(map(int, key.split(','))): [[fmpq(x) for x in row] for row in block]
            for key, block in edges.items()}


def serialize_source(means, edges):
    return {'means': [[str(x) for x in row] for row in means],
            'edges': encode_edges(edges)}


def reconstruct(n, words, amplitudes, data):
    """Blind rational inverse; no planted parameter or initial guess."""
    words = [tuple(w) for w in words]
    if words != probe_words(n):
        raise ValueError('Expected the prescribed ordered probe list.')
    m = n//2
    if len(amplitudes) != m+1 or 0 in amplitudes:
        raise ValueError('Need floor(n/2)+1 nonzero amplitudes.')
    if len({t*t for t in amplitudes}) != m+1:
        raise ValueError('Amplitude squares must be distinct.')
    v = fmpq_mat([[fmpq(t)**(n-2*k) for k in range(m+1)] for t in amplitudes])
    layers = v.solve(fmpq_mat(data))
    position = {w: j for j, w in enumerate(words)}
    tau = layers[0, position[word(n)]]
    if not tau:
        raise ValueError('Reference mean product vanishes.')
    h = [[fmpq(1)] + [layers[0, position[word(n, [(i, a)])]]/tau
                       for a in (1, 2)] for i in range(n)]

    def adapted(k, w):
        sites = [i for i, a in enumerate(w) if a]
        value = fmpq(0)
        for bits in itertools.product((0, 1), repeat=len(sites)):
            kept, coefficient = [], 1/tau
            for i, keep in zip(sites, bits):
                if keep:
                    kept.append((i, w[i]))
                else:
                    coefficient *= -h[i][w[i]]
            value += coefficient*layers[k, position[word(n, kept)]]
        return value

    outside = {(i, j): [[adapted(1, word(n, [(i, a), (j, b)]))
                         for b in (1, 2)] for a in (1, 2)]
               for i, j in itertools.combinations(range(n), 2)}
    rowsums = {(i, a): adapted(1, word(n, [(i, a)]))
               for i in range(n) for a in (1, 2)}
    total = adapted(1, word(n))
    triples = triple_words(n)
    matrix, keys = mixed_system(n, outside, triples)
    determinant = matrix.det()
    if not determinant:
        raise ValueError('Mixed-edge recovery matrix is singular.')
    rhs = []
    for w in triples:
        sites = [i for i, a in enumerate(w) if a]
        value = -adapted(2, w)
        for k in sites:
            i, j = [v for v in sites if v != k]
            value += oriented(outside, i, j, w[i]-1, w[j]-1)*rowsums[k, w[k]]
        rhs.append([value])
    solved = matrix.solve(fmpq_mat(rhs))
    mixed = {key: solved[i, 0] for i, key in enumerate(keys)}
    for (i, a), expected_sum in rowsums.items():
        if sum(mixed[i, a, j] for j in range(n) if j != i) != expected_sum:
            raise ValueError('Inconsistent mixed-edge row sums.')
    complement = {}
    for i, j in outside:
        choices = [(a, b) for a, b in itertools.product((1, 2), repeat=2)
                   if outside[i, j][a-1][b-1]]
        if not choices:
            raise ValueError('A required outside edge block vanishes.')
        a, b = choices[0]
        cross = ((rowsums[i, a]-mixed[i, a, j])*(rowsums[j, b]-mixed[j, b, i])
                 - sum(mixed[i, a, k]*mixed[j, b, k]
                       for k in range(n) if k not in (i, j)))
        complement[i, j] = ((adapted(2, word(n, [(i, a), (j, b)]))-cross)
                            /outside[i, j][a-1][b-1])
    sums = [sum(value for edge, value in complement.items() if i in edge)
            for i in range(n)]
    pure = {(i, j): value+total-(sums[i]+sums[j])/(n-3)
            for (i, j), value in complement.items()}
    if sum(pure.values()) != total:
        raise ValueError('Inconsistent pure-edge total.')
    normalized = {}
    for i, j in outside:
        normalized[i, j] = [[pure[i, j], mixed[j, 1, i], mixed[j, 2, i]],
                            [mixed[i, 1, j], *outside[i, j][0]],
                            [mixed[i, 2, j], *outside[i, j][1]]]
    bases = [fmpq_mat([[1, 0, 0], [row[1], 1, 0], [row[2], 0, 1]]) for row in h]
    means = [list(row) for row in h]
    means[-1] = [tau*x for x in means[-1]]
    edges = {}
    for (i, j), block in normalized.items():
        transformed = bases[i]*fmpq_mat(block)*bases[j].transpose()
        if j == n-1:
            transformed *= tau
        edges[i, j] = transformed.tolist()
    return {'source': serialize_source(means, edges), 'tau': str(tau),
            'mixed_dimension': len(keys), 'mixed_determinant': str(determinant),
            'normalized_edges': encode_edges(normalized)}


def canonical_source(means, edges):
    scale = [1/fmpq(row[0]) for row in means[:-1]]
    last = fmpq(1)
    for x in scale:
        last /= x
    scale.append(last)
    return serialize_source([[s*fmpq(x) for x in row] for s, row in zip(scale, means)],
                            {e: [[scale[e[0]]*scale[e[1]]*fmpq(x) for x in row]
                                 for row in block] for e, block in edges.items()})


def align_mean_space(sources):
    """Rational relative gauges; each resulting column has an unknown scalar."""
    n = len(sources[0]['means'])
    reference = decode_edges(sources[0]['edges'])
    aligned = []
    for source in sources:
        edges = decode_edges(source['edges'])
        ratios = {}
        for e, block in reference.items():
            a, b = next((a, b) for a, b in itertools.product(range(3), repeat=2)
                        if block[a][b])
            ratio = edges[e][a][b]/block[a][b]
            if not ratio or any(edges[e][a][b] != ratio*block[a][b]
                                for a, b in itertools.product(range(3), repeat=2)):
                raise ValueError('Covariance blocks do not have a common site gauge.')
            ratios[e] = ratio
        relative = [fmpq(1)]
        for i in range(1, n):
            k = next(k for k in range(1, n) if k != i)
            relative.append(ratios[0, k]/ratios[min(i, k), max(i, k)])
        # Pair products must be one common scalar, even when no root is taken.
        pair_scalars = {ratios[i, j]*relative[i]*relative[j] for i, j in reference}
        if len(pair_scalars) != 1:
            raise ValueError('Inconsistent relative scaling cycles.')
        aligned.append([str(relative[i]*fmpq(x))
                        for i, row in enumerate(source['means']) for x in row])
    return aligned


def source_fixture(n, seed, observations=4, edge_width=2):
    rng = random.Random(seed)
    edges = {(i, j): [[rng.randint(-edge_width, edge_width)+(3 if a == b and a else 0)
                       for b in range(3)] for a in range(3)]
             for i, j in itertools.combinations(range(n), 2)}
    means = [[[rng.randint(1, 3), rng.randint(-2, 2), rng.randint(-2, 2)]
              for _ in range(n)] for _ in range(observations)]
    return means, edges


def build_example(n, seed, observations=4, edge_width=2):
    means, edges = source_fixture(n, seed, observations, edge_width)
    words = probe_words(n)
    amplitudes = list(range(1, n//2+2))
    recovered, data_sets = [], []
    for s, setting in enumerate(means):
        data, bound = forward_data(setting, edges, words, amplitudes)
        try:
            inverse = reconstruct(n, words, amplitudes, data)
        except ValueError as error:
            raise ValueError(f'setting {s}: {error}') from error
        assert inverse['source'] == canonical_source(setting, edges)
        recovered.append(inverse)
        data_sets.append({'values': data, 'integer_majorant': bound})
    aligned = align_mean_space([result['source'] for result in recovered])
    rank = fmpq_mat(aligned).rank()
    assert rank == observations
    return {'sites': n, 'seed': seed, 'edge_width': edge_width, 'observations': observations,
            'probe_count': len(words), 'scalars_per_observation': len(words)*len(amplitudes),
            'full_sweep_entries_per_observation': 3**n*len(amplitudes),
            'words': words, 'amplitudes': amplitudes,
            'planted_means': means, 'planted_edges': encode_edges(edges),
            'data_sets': data_sets, 'recovered': recovered,
            'aligned_mean_columns': aligned, 'mean_rank': rank}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=HERE/'controlled-amplitude-recovery-certificate.json')
    args = parser.parse_args()
    examples, failed_attempts = [], []
    for n in (4, 5, 6, 7, 9, 11):
        attempts = [(a, width) for width in (2, 20) for a in range(5)]
        for attempt, width in attempts:
            seed = 270900+n+1000*attempt
            try:
                example = build_example(n, seed, edge_width=width)
                break
            except ValueError as error:
                failed_attempts.append({'sites': n, 'seed': seed, 'edge_width': width,
                                        'error': str(error)})
                print(f'n={n}, seed={seed}, width={width}: retained failure: {error}', flush=True)
        else:
            raise RuntimeError('No accepted example in ten attempts.')
        examples.append(example)
        print(f'n={n}: four sources recovered exactly, '
              f'{example["scalars_per_observation"]} scalars per sweep, rank four', flush=True)
    certificate = {'schema': 1, 'data_model': 'F(t*mu,R), mean-only amplitude control',
                   'claim': 'Conditional global rational inverse; not fixed-tensor compression',
                   'full_tensors_constructed': False, 'examples': examples,
                   'failed_attempts': failed_attempts}
    args.output.write_text(json.dumps(certificate, indent=2)+'\n')
    print(f'Wrote {args.output.name}; sha256={hashlib.sha256(args.output.read_bytes()).hexdigest()}')


if __name__ == '__main__':
    main()
