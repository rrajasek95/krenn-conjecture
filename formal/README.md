# Lean formalization

The completed proof is the Lean project in [all-orders/](all-orders/README.md).
It uses Lean 4.35.0 and the module system. Start with the
[repository build instructions](../README.md#run-the-lean-formalization).

| File | Purpose |
| --- | --- |
| [Challenge.lean](all-orders/Challenge.lean) | The statement, with the upstream definitions; imports only Mathlib. |
| [Solution.lean](all-orders/Solution.lean) | The proof of the same statement. |
| [comparator.json](all-orders/comparator.json) | Names the statement that the registry compares between the two. |
| [formalization.yaml](all-orders/formalization.yaml) | Provenance, sources, authorship, and review record. |

The earlier phase-one lemmas and the separate eight-site project were removed
from the working tree; they remain in the repository history.
