#!/usr/bin/env python3
"""Exact exploration of sums of Gaussian cross-moment tensors.

This is a research certificate, not part of the Lean-verified Krenn--Gu proof.
Uses only numpy and python-flint. Run with the repository's .venv/bin/python.
The script prints JSON and does not write files unless --output is supplied.

Each component has its own arbitrary means and cross-site covariances.
Weights are absorbed into the component tensors. Within-site covariances and
separate probability weights are not identifiable from this observation.
The chart fixes mu_i[0]=1 for i<n-1 using product-one site scalings.

Checks: exact Jacobian ranks of sums; independent scalar recursions for every
Jacobian and directional-Hessian column at selected output words; nonzero
maximal minors; and a sufficient certificate for a finite projective Gauss
map. The latter needs rank([J,H_v])-rank(J)=dim(image)-1. If that rank is
smaller, no conclusion about the full Gauss map follows from this one v.

Theorems to combine with these certificates, checking their hypotheses:
https://arxiv.org/html/2210.13524v3 (Massarenti--Mella, Theorem 1.5)
https://arxiv.org/html/2312.12335v2 (Blomenhofer--Casarotti, Theorem 1.1)
"""

import argparse
from functools import lru_cache
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import sys

import numpy as np
from flint import nmod_mat


def source(n, seed):
    rng = random.Random(seed)
    means = [[rng.randrange(-3, 4) for _ in range(3)] for _ in range(n)]
    for i in range(n - 1):
        means[i][0] = 1
    means[-1][0] = rng.randrange(1, 4)
    edges = {e: [[rng.randrange(-3, 4) for _ in range(3)] for _ in range(3)]
             for e in itertools.combinations(range(n), 2)}
    return means, edges


def parameters(n):
    return ([('mu', i, a) for i in range(n) for a in range(3)
             if not (i < n - 1 and a == 0)]
            + [('R', i, j, a, b) for i, j in itertools.combinations(range(n), 2)
               for a in range(3) for b in range(3)])


def support(key):
    return ((key[1],), (key[2],)) if key[0] == 'mu' else (key[1:3], key[3:5])


def tensors_and_jacobian(means, edges, direction=None):
    n = len(means)
    keys = parameters(n)
    dmu = np.zeros((n, 3), dtype=np.int64)
    dedges = {e: np.zeros((3, 3), dtype=np.int64) for e in edges}
    if direction is not None:
        for key, value in zip(keys, direction):
            if key[0] == 'mu':
                dmu[key[1], key[2]] = value
            else:
                dedges[key[1:3]][key[3], key[4]] = value

    @lru_cache(None)
    def build(sites):
        if not sites:
            return np.array(1, dtype=np.int64), np.array(0, dtype=np.int64)
        i, *rest = sites
        base, dbase = build(tuple(rest))
        row = np.array(means[i]).reshape((3,) + (1,) * len(rest))
        drow = dmu[i].reshape(row.shape)
        value = row * base[None]
        derivative = drow * base[None] + row * dbase[None]
        for position, j in enumerate(rest, 1):
            base, dbase = build(tuple(k for k in rest if k != j))
            block = np.array(edges[i, j]).reshape((3, 3) + (1,) * (len(rest) - 1))
            dblock = dedges[i, j].reshape(block.shape)
            value += np.moveaxis(block * base[None, None], 1, position)
            derivative += np.moveaxis(dblock * base[None, None] + block * dbase[None, None], 1, position)
        return value, derivative

    jac = np.zeros((3**n, len(keys)), dtype=np.int64)
    hess = np.zeros_like(jac)
    for col, key in enumerate(keys):
        sites, colours = support(key)
        index = [slice(None)] * n
        for i, a in zip(sites, colours):
            index[i] = a
        value, derivative = build(tuple(i for i in range(n) if i not in sites))
        jac[:, col].reshape((3,) * n)[tuple(index)] = value
        hess[:, col].reshape((3,) * n)[tuple(index)] = derivative
    tensor, dtensor = build(tuple(range(n)))
    if direction is not None:
        assert np.array_equal(jac @ direction, dtensor.reshape(-1))
    return tensor.reshape(-1), jac, hess


def scalar_audit(means, edges, jac, hess, direction, seed):
    """Python-integer scalar recursion, independent of tensor broadcasting."""
    n = len(means)
    keys = parameters(n)
    rng = random.Random(seed)
    words = [tuple(rng.randrange(3) for _ in range(n)) for _ in range(9)]
    for word in words:
        @lru_cache(None)
        def moment(sites):
            if not sites:
                return 1
            i, *rest = sites
            value = means[i][word[i]] * moment(tuple(rest))
            return value + sum(edges[i, j][word[i]][word[j]] * moment(tuple(k for k in rest if k != j)) for j in rest)

        def partial(key, removed=()):
            sites, colours = support(key)
            if set(sites).intersection(removed) or any(word[i] != a for i, a in zip(sites, colours)):
                return 0
            return moment(tuple(i for i in range(n) if i not in sites and i not in removed))

        row = sum(a * 3**(n - i - 1) for i, a in enumerate(word))
        for col, key in enumerate(keys):
            assert int(jac[row, col]) == partial(key)
            sites, colours = support(key)
            expected = 0
            if all(word[i] == a for i, a in zip(sites, colours)):
                expected = sum(int(v) * partial(other, sites) for v, other in zip(direction, keys))
            assert int(hess[row, col]) == expected
    return {'words': words, 'all_columns_checked': len(keys), 'integer_checks_passed': True}


def modular(matrix, prime):
    return nmod_mat((matrix % prime).tolist(), prime)


def pivot_columns(reduced, rank):
    return [next(j for j in range(reduced.ncols()) if reduced[i, j]) for i in range(rank)]


def minor_certificate(matrix, prime):
    mod = modular(matrix, prime)
    reduced, rank = mod.rref()
    columns = pivot_columns(reduced, rank)
    selected = nmod_mat([[mod[i, j] for j in columns] for i in range(mod.nrows())], prime)
    transposed_reduced, row_rank = selected.transpose().rref()
    assert row_rank == rank
    rows = pivot_columns(transposed_reduced, rank)
    minor = nmod_mat([[mod[i, j] for j in columns] for i in rows], prime)
    determinant = int(minor.det())
    assert determinant != 0
    # An independent vectorized elimination verifies the same nonzero minor.
    a = np.array([[int(mod[i, j]) for j in columns] for i in rows], dtype=np.int64)
    independent_det = 1
    for k in range(rank):
        pivot = next(i for i in range(k, rank) if a[i, k])
        if pivot != k:
            a[[k, pivot]] = a[[pivot, k]]
            independent_det = -independent_det
        value = int(a[k, k])
        independent_det = independent_det * value % prime
        if k + 1 < rank:
            factors = a[k + 1:, k] * pow(value, -1, prime) % prime
            a[k + 1:, k + 1:] = (a[k + 1:, k + 1:] - factors[:, None] * a[k, k + 1:]) % prime
            a[k + 1:, k] = 0
    assert independent_det % prime == determinant
    return {'prime': prime, 'shape': list(matrix.shape), 'rank_mod_prime': rank,
            'minor_rows': rows, 'minor_columns': columns, 'minor_determinant': determinant,
            'independent_minor_elimination_passed': True}


def run(n, components, prime, seed):
    dim = 3*n + 9*math.comb(n, 2) - (n - 1)
    jacobians = []
    records = []
    for component in range(components):
        means, edges = source(n, seed + component)
        rng = random.Random(seed + 10000 + component)
        direction = np.array([rng.randrange(-2, 3) for _ in parameters(n)], dtype=np.int64)
        tensor, jac, hess = tensors_and_jacobian(means, edges, direction)
        audit = scalar_audit(means, edges, jac, hess, direction, seed + 20000 + component)
        jacobians.append(jac)
        if component == 0:
            single = minor_certificate(jac, prime)
            gauss = minor_certificate(np.concatenate([jac, hess], axis=1), prime)
            gauss['projected_hessian_rank'] = gauss['rank_mod_prime'] - single['rank_mod_prime']
            gauss['finite_projective_gauss_map_certified'] = (
                single['rank_mod_prime'] == dim and gauss['projected_hessian_rank'] == dim - 1)
            gauss['direction'] = direction.tolist()
        total = np.concatenate(jacobians, axis=1)
        record = minor_certificate(total, prime)
        record.update({'components': component + 1, 'parameter_bound': min(3**n, (component + 1)*dim),
                       'scalar_derivative_audit': audit})
        records.append(record)
        print(f'n={n}, components={component+1}, exact rank={record["rank_mod_prime"]}, bound={record["parameter_bound"]}', file=sys.stderr, flush=True)
    serial_sources = [dict(seed=seed+i, means=source(n, seed+i)[0], edges=[{'sites': list(e), 'weights': b} for e, b in source(n, seed+i)[1].items()]) for i in range(components)]
    return {'status': 'exact computational witness; theorem hypotheses require the accompanying argument',
            'sites': n, 'local_dimension': 3, 'component_chart_dimension': dim,
            'ambient_dimension': 3**n, 'sources': serial_sources, 'gauss_map_check': gauss,
            'secant_checks': records, 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--sites', type=int, default=7)
    parser.add_argument('--components', type=int, default=3)
    parser.add_argument('--prime', type=int, default=1009)
    parser.add_argument('--seed', type=int, default=20261002)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = run(args.sites, args.components, args.prime, args.seed)
    encoded = json.dumps(report, indent=2) + '\n'
    if args.output:
        args.output.write_text(encoded)
        print(json.dumps({'certificate': str(args.output), 'gauss_map': report['gauss_map_check']['finite_projective_gauss_map_certified'],
                          'ranks': [x['rank_mod_prime'] for x in report['secant_checks']]}))
    else:
        print(encoded)
