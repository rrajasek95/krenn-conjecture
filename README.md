# Krenn–Gu conjecture

A Lean 4 proof, with a written proof, of the Krenn–Gu conjecture on
monochromatic quantum graphs in its complex weighted form: for every even
`N ≥ 6` and every `D ≥ 3`, no assignment of complex weights to the
endpoint-coloured edges of the complete graph on `N` vertices gives matching
amplitude `1` to each of the `D` monochromatic vertex colourings and `0` to
every other colouring. In quantum optics, this says that photon-pair sources
and linear optics alone cannot produce a GHZ state of local dimension three
or more on six or more photons.

## Status

- **Machine-checked.** The proof is registered in the Palomar registry as
  [PALOMAR-2026-11-27-000065](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000065).
  It uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.
- **Upstream.** [Formal Conjectures PR #6627](https://github.com/google-deepmind/formal-conjectures/pull/6627)
  marks the statement as solved there and derives the special cases and the
  real-weight statements from it.
- **Written proof.** [A two-replica proof of the Krenn–Gu conjecture](proofs/krenn-gu-all-orders-paper.pdf)
  is the account the Lean proof follows. It has not been peer reviewed.

## Check the proof

Install Git and [elan](https://github.com/leanprover/elan#installation), which
provides `lean` and `lake`. The project pins Lean 4.35.0 and the matching
Mathlib revision.

```sh
git clone https://github.com/rrajasek95/krenn-conjecture.git
cd krenn-conjecture/formal/all-orders
lake exe cache get
lake build
```

The build ends with one expected warning: the statement in
[`Challenge.lean`](formal/all-orders/Challenge.lean) is left as `sorry`, and
[`Solution.lean`](formal/all-orders/Solution.lean) proves the same statement.
To see the axioms the proof depends on:

```sh
echo 'import Solution
#print axioms MonochromaticQuantumGraph.eqSystem_no_solution_ge6_ge3' > /tmp/Axioms.lean
lake env lean /tmp/Axioms.lean
```

## Read the proof

- [The paper](proofs/krenn-gu-all-orders-paper.pdf) and its
  [LaTeX source](proofs/krenn-gu-all-orders-paper.tex).
- [Guide to the Lean proof](formal/all-orders/README.md): which module proves
  which step.
- [Illustrated guide to the argument](explainers/ALL-ORDERS-PROOF.md), at
  undergraduate level.

## Follow-up research

The [research pages](research/README.md) collect three lines of work that
grew out of the proof: how fast the production rate must fall as the output
approaches a GHZ state, which sources produce a W state at the best rate, and
which of the proof's methods are useful for design and for recovering a
source from its output. These are written arguments with exact supporting
checks. They are not machine-checked and have not been independently
audited.

## Repository layout

| Location | Contents |
| --- | --- |
| [formal/all-orders/](formal/all-orders/README.md) | The Lean proof. |
| [proofs/](proofs/README.md) | The paper, its source, and supporting material. |
| [research/](research/README.md) | The follow-up projects and how to replay their checks. |
| [notes/](notes/), [computations/](computations/) | The notes and computation packages the research pages depend on. |
| [explainers/](explainers/README.md) | Illustrated guides to the proof and the research. |

The notes, computations and partial results from the search that led to the
proof are no longer on `main`. They remain available at the tag
[`archive-2026-11-27`](https://github.com/rrajasek95/krenn-conjecture/tree/archive-2026-11-27).

## Licence

Apache-2.0; see [LICENSE](LICENSE).
