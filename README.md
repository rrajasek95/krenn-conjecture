# Krenn–Gu conjecture

Lean formalization and written proof of the complex weighted equation-system
conjecture: for every even `N ≥ 6` and every `D ≥ 3`, no assignment of complex
edge weights has matching amplitude `1` on every monochromatic vertex colouring
and `0` on every other colouring.

**Status:** the full complex theorem is Lean-verified, with no proof holes or
additional axioms. The proof uses only `propext`, `Classical.choice`, and
`Quot.sound`. The Lean project is laid out for the
[Palomar registry](https://palomar-registry.org/), and
[Formal Conjectures PR #6627](https://github.com/google-deepmind/formal-conjectures/pull/6627)
records the result upstream.

[Paper PDF](proofs/krenn-gu-all-orders-paper.pdf) ·
[Statement](formal/all-orders/Challenge.lean) ·
[Proof of the statement](formal/all-orders/Solution.lean) ·
[Proof-module guide](formal/all-orders/README.md)

## Run the Lean formalization

Install Git and [elan](https://github.com/leanprover/elan#installation), which
provides `lean` and `lake`. The project pins Lean **4.35.0** and the matching
Mathlib revision.

```sh
git clone https://github.com/rrajasek95/krenn-conjecture.git
cd krenn-conjecture/formal/all-orders
lake exe cache get
lake build
```

The build ends with one expected warning: the statement in `Challenge.lean` is
left as `sorry`, and `Solution.lean` proves the same statement. To see the
axioms the proof depends on, run

```sh
echo 'import Solution
#print axioms MonochromaticQuantumGraph.eqSystem_no_solution_ge6_ge3' > /tmp/Axioms.lean
lake env lean /tmp/Axioms.lean
```

which prints `[propext, Classical.choice, Quot.sound]`.

## Read the proof

- [Cited paper](proofs/krenn-gu-all-orders-paper.pdf) and
  [LaTeX source](proofs/krenn-gu-all-orders-paper.tex).
- [Written all-orders argument](proofs/krenn-gu-all-orders-two-replica-proof.md).
- [Lean proof chain](formal/all-orders/README.md), from matching coefficients
  through diagonalisation and endpoint identities to the graph contradiction.
- [Statement](formal/all-orders/Challenge.lean), which copies the upstream Formal Conjectures definitions.
- [Statement-fidelity audit](formal/all-orders/EXACT-UPSTREAM-STATEMENT-AND-CLOSURE-AUDIT-2026-09-26.md).
- [Illustrated undergraduate guides](explainers/README.md), including the complete proof walkthrough.

## Timeline

Milestones are listed newest first. Written-proof audits and Lean verification
are identified separately; dates follow the repository's Pacific-time records.

- [2026-09-26] Verified real-to-complex transfer and five exact real corollaries; added their proof links to PR #6627.
- [2026-09-26] Completed the full complex Lean theorem for every even `N ≥ 6` and `D ≥ 3`; submitted the fixed proof link for upstream review.
- [2026-09-26] Published the cited all-orders paper and its LaTeX source.
- [2026-09-26] Recorded the complete written two-replica proof and its internal analytic audits.
- [2026-09-26] Froze the audited package for global diagonal reduction and the general eight- and ten-site results.
- [2026-08-26] Archived the research program and computational results through August.
- [2026-08-19] Recorded the audited written obstruction for diagonal eight-site sources.
- [2026-08-14] Recorded the audited conditional clean-pair descent theorem.

[Historical records and source commits](docs/history/README.md) preserve the
earlier proof frontier and the scope of each milestone.

## Repository guide

| Location | Contents |
| --- | --- |
| [formal/](formal/README.md) | Completed Lean proof, with the statement, the proof, and the registry metadata. |
| [proofs/](proofs/) | Paper, LaTeX sources, written proofs, and presentation build scripts. |
| [explainers/](explainers/README.md) | Illustrated undergraduate guides to the proof and its consequences. |
| [research/](research/README.md) | Follow-up subprojects, current frontiers, and a shared replay command. |
| [certification/](certification/) | Frozen historical proof packages, audits, and exact replay records. |
| [docs/history/](docs/history/README.md) | Archived overview, proof sketch, and milestone references. |
| [notes/](notes/) | Research notes and intermediate arguments, with their original evidence status. |
| [computations/](computations/) | Research scripts and experiments; older root-level outputs are in [archive/](computations/archive/README.md). |
| [references/](references/) | Background literature. |

For a reproducible citation, link the statement in
[`Challenge.lean`](formal/all-orders/Challenge.lean) at a fixed commit.

## Research subprojects

Each subproject collects its results, open questions, illustrated guides,
and reproducible checks.
The rate and design results are written research with exact supporting checks;
independent audit is pending. The unrestricted targets below remain open.

| Subproject | Results so far and next question |
| --- | --- |
| [GHZ fidelity and rate](research/ghz-rates/README.md) | An unrestricted exponent of $1/14$, cofactor tests for local square-root laws, and star-based fidelity gaps; pursuing the unrestricted square-root law. |
| [Optimal W-state design](research/w-state-design/README.md) | A universal factor-two guarantee, all-even local optimality, and exact optima for broad classes; pursuing the exact global optimum. |
| [Response identities and reconstruction](research/response-methods/README.md) | Reusable optimization certificates, source balancing, stability estimates, and source-reconstruction methods. |

[Research overview and replay instructions](research/README.md) ·
[Illustrated guides](explainers/README.md)
