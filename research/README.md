# Research subprojects

Follow-up questions and reusable methods arising from the Krenn–Gu proof.
The [main README](../README.md) is the entry point for the completed,
Lean-verified exact theorem.

| Project | Main question | Current frontier |
| --- | --- | --- |
| [GHZ fidelity and rate](ghz-rates/README.md) | How quickly must production rate vanish as GHZ fidelity approaches one? | An unrestricted six-site exponent of $1/14$, cofactor tests for local square-root laws through response rank loss, and star-based fidelity gaps. The unrestricted square-root law is open. |
| [Optimal W-state design](w-state-design/README.md) | What is the best exact W-state rate at every even site count? | A universal factor-two guarantee, all-even local optimality, and exact optima for broad support and core classes. The exact unrestricted optimum is open. |
| [Response identities and reconstruction](response-methods/README.md) | Which proof tools help with design, stability, and source recovery? | Exact optimization certificates, balancing and response identities, and separate source-reconstruction results. |

## Exploratory notes

These notes from October 2, 2026 open further directions. They are drafts:
they have not been audited, are not part of the three projects above, and
are not run by `research/verify.py`. Each has a finite check that passes;
the general statements rest on the written arguments in the notes.

| Note | Finite check |
| --- | --- |
| [Matching tensors: exact subrank, tensor powers, and degeneration](../notes/matching-subrank-beyond-krenn-2026-10-02.md) | [verify.py](../computations/matching-subrank-2026-10-02/verify.py) |
| [A monomial degeneration barrier and a nonnegative GHZ fidelity gap](../notes/matching-border-frontier-2026-10-02.md) | [verify.py](../computations/matching-border-2026-10-02/verify.py) |
| [From matching tensors to explicit matrix-multiplication barriers](../notes/matching-matrix-multiplication-barriers-2026-10-02.md) | [verify.py](../computations/matching-matrix-barriers-2026-10-02/verify.py) |
| [Returning to matrix multiplication: a direct Wick tensor target](../notes/wick-matrix-multiplication-route-2026-10-02.md) | [verify.py](../computations/wick-matrix-multiplication-2026-10-02/verify.py) |
| [Identifying mixtures from one Gaussian cross moment](../notes/cross-moment-mixture-identifiability-2026-10-02.md) | [verify_mixture_geometry.py](../computations/cross-moment-mixtures-2026-10-02/verify_mixture_geometry.py) |

## How to read the evidence

The rate and design results are **written proofs with exact supporting
checks; independent audit is pending**. They have not been added to the
Lean-verified theorem. Finite checks establish their stated identities,
certificates, and examples; the general claims also depend on the written
arguments. Numerical searches are labelled separately.

Each project page links to its accessible guides, precise statements, and
replay packages. The [explainer collection](../explainers/README.md) includes
diagrams and offline browser editions at undergraduate mathematics level.

## Reproduce the follow-up checks

From the repository root, with Python 3.11 or later:

~~~sh
python3 research/verify.py
~~~

This runs the 41 rate, design, and shared-method packages in normal and
optimized Python, compares their JSON outputs with the saved receipts, and
checks their recorded repository-file hashes. It uses the standard library
and does not run the optional numerical searches or rebuild the Lean proof.
Source-reconstruction checks have their own entry points on the
[methods page](response-methods/README.md).

Package directories retain their dated names so that proof sources,
dependencies, and receipts stay together. These project pages provide stable
links as the research develops.
