/-
Copyright 2026 Rishi Rajasekaran.
Released under Apache 2.0 license.

The definitions in namespace `MonochromaticQuantumGraph` are copied verbatim from
`FormalConjectures/Paper/MonochromaticQuantumGraph.lean` in
https://github.com/google-deepmind/formal-conjectures at commit
f606af160664c5a10952e9a957b100a1cd45bbeb, Copyright 2026 The Formal Conjectures Authors,
licensed under the Apache License, Version 2.0.
-/

module

public import Mathlib.Algebra.BigOperators.Group.List.Basic
public import Mathlib.Algebra.Group.Even
public import Mathlib.Basic.Complex.Basic
public import Mathlib.Data.List.Chain

/-!
# The Krenn–Gu conjecture on monochromatic quantum graphs: all even orders

A *monochromatic quantum graph* on `N` vertices with `D` colours is an assignment of a weight
to every edge of the complete graph `K_N` and every pair of endpoint colours, such that the
weighted sum over perfect matchings inducing a given vertex colouring is `1` when the colouring
is constant and `0` otherwise. Krenn and Gu conjectured that for `N ≥ 6` no such weighting
exists with three or more colours. In quantum optics this says that probabilistic photon-pair
sources and linear optics alone cannot produce a GHZ state of local dimension at least three
on six or more photons.

This file states the result. A weighting is a function `W : WeightsN N D α`, the
perfect-matching sum of an inherited vertex colouring `ι : V N → Fin D` is `pmSumN N D W ι`,
and `EqSystemN N D W` is the conjunction of all the equations above.

## Main statement

* `MonochromaticQuantumGraph.eqSystem_no_solution_ge6_ge3`: for every even `N ≥ 6` and every
  `D ≥ 3`, there is no complex weighting `W` with `EqSystemN N D W`.

The weights are arbitrary complex numbers: they need not be real, nonnegative, or symmetric
in the two endpoint colours, and no edge is assumed to be absent.

The definitions and the statement are those of the Formal Conjectures file
`FormalConjectures/Paper/MonochromaticQuantumGraph.lean`, with its `category`, `AMS` and
`formal_proof` attributes removed. The statement there is named
`MonochromaticQuantumGraph.eqSystem_no_solution_ge6_ge3`, as here.

## References

* M. Krenn, X. Gu, A. Zeilinger, "Quantum Experiments and Graphs: Multiparty States as
  Coherent Superpositions of Perfect Matchings", Physical Review Letters 119, 240403 (2017).
* M. Krenn, X. Gu, D. Soltész, "Questions on the Structure of Perfect Matchings inspired by
  Quantum Physics", arXiv:1902.06023.
* MathOverflow question 311325, "Vertex coloring inherited from perfect matchings (motivated
  by quantum physics)".
-/

@[expose] public section

namespace MonochromaticQuantumGraph

/-- Vertices of $K_N$. -/
abbrev V (N : Nat) := Fin N

/-- Edge label for $K_N$ with endpoint indices in `Fin D`.

We *intend* to build edges only with `u < v` (so undirected edges are represented once),
and our enumeration always pairs the first vertex in an ordered list with a later vertex.
-/
structure EdgeN (N D : Nat) where
  u : V N
  v : V N
  i : Fin D
  j : Fin D
deriving DecidableEq

/-- Weights on edges. -/
abbrev WeightsN (N D : Nat) (α : Type) := EdgeN N D → α

/-- Helper: build an `EdgeN` from endpoints and endpoint indices. -/
def mkEdge {N D : Nat} (u v : V N) (i j : Fin D) : EdgeN N D :=
  ⟨u, v, i, j⟩

/-- Ordered vertex list $[0, 1, \ldots, N-1]$. -/
def vertices : (N : Nat) → List (V N)
  | 0 => []
  | N + 1 =>
      (0 : Fin (N + 1)) :: (vertices N).map Fin.succ

/-
## `allEqual`: "all indices are equal"

We package the property "all indices `ι v` are equal" as a chain condition along a vertex list.

Concretely, `allEqualList ι L` means that the relation `ι v = ι w` holds between adjacent elements
of `L`. We implement this with `List.IsChain`, which is convenient for later reasoning and provides
good simp/decidability support.
-/

/-- Chain-equality along a list of vertices. -/
def allEqualList {N D : Nat} (ι : V N → Fin D) (L : List (V N)) : Prop :=
  List.IsChain (fun v w => ι v = ι w) L

/-- All indices equal on `Fin N` (using the canonical ordered vertex list). -/
def allEqual {N D : Nat} (ι : V N → Fin D) : Prop :=
  allEqualList ι (vertices N)

/-- Instance: `allEqualList ι L` is decidable. -/
instance {N D : Nat} (ι : V N → Fin D) (L : List (V N)) :
    Decidable (allEqualList ι L) := by
  letI : DecidableRel (fun v w : V N => ι v = ι w) := fun v w => inferInstance
  unfold allEqualList
  infer_instance

/-- Instance: `allEqual ι` is decidable. -/
instance {N D : Nat} (ι : V N → Fin D) : Decidable (allEqual ι) := by
  unfold allEqual
  infer_instance

/-
## Perfect matching sum, general `N`

Fix a semiring `α`, a weight function `W : WeightsN N D α`, and an index assignment
`ι : V N → Fin D`. The next definitions compute the sum over perfect matchings of the complete graph
on `N` vertices, where each edge is selected with the endpoint indices given by `ι`.

We define an auxiliary function `pmSumListAux W ι n L` with a decreasing fuel parameter `n`
(used only for termination). In the intended use, we call it with `n = L.length`.

Intuition (when `n = L.length`):

* `n = 0` : the empty matching contributes `1` (empty product).
* `n = 1` : odd number of vertices, so no perfect matchings; value `0`.
* `n = n' + 2` and `L = v :: vs`:
  pair `v` with each `u ∈ vs`, multiply the edge weight by the recursive contribution on the
  remaining vertices `vs.erase u`, and sum over `u`.
-/

/-- Auxiliary perfect-matching sum on a vertex list, using a fuel parameter `n` for termination.

When called as `pmSumListAux W ι L.length L`, this computes the weighted sum over all perfect
matchings on the vertices in `L`. The recursion pairs the head vertex with each later vertex and
recurses on the remaining vertices.

For lists of odd length, there are no perfect matchings and the value is `0`. -/
def pmSumListAux {α : Type} [Semiring α] {N D : Nat}
    (W : WeightsN N D α) (ι : V N → Fin D) :
    Nat → List (V N) → α
  | 0, _ => 1
  | 1, _ => 0
  | _ + 2, [] => 1
  | _ + 2, [_] => 0
  | n + 2, v :: vs =>
      (vs.map (fun u =>
          W (mkEdge v u (ι v) (ι u)) *
            pmSumListAux W ι n (vs.erase u)
        )).sum

/-- Perfect-matching sum on a list: run `pmSumListAux` with `fuel = L.length`. -/
def pmSumList {α : Type} [Semiring α] {N D : Nat}
    (W : WeightsN N D α) (ι : V N → Fin D) (L : List (V N)) : α :=
  pmSumListAux W ι L.length L

/-- The perfect-matching sum for $K_N$: use the canonical ordered vertex list `vertices N`. -/
def pmSumN {α : Type} [Semiring α] (N D : Nat)
    (W : WeightsN N D α) (ι : V N → Fin D) : α :=
  pmSumList W ι (vertices N)

/-- The monochromatic quantum graph equation system for $K_N$.

For every index assignment $\iota : V_N \to \mathrm{Fin}\, D$, the perfect-matching sum equals $1$
if $\iota$ is constant (monochromatic inherited vertex colouring), and equals $0$ otherwise. -/
def EqSystemN {α : Type} [Semiring α] (N D : Nat) (W : WeightsN N D α) : Prop :=
  ∀ ι : V N → Fin D,
    pmSumN N D W ι =
      (if allEqual ι then (1 : α) else (0 : α))

/-- **Krenn–Gu conjecture, all even orders.** For every even $N \geq 6$ and every $D \geq 3$
there is no solution to the monochromatic quantum graph equation system over $\mathbb{C}$. -/
theorem eqSystem_no_solution_ge6_ge3 :
    ∀ N D : Nat, N ≥ 6 → Even N → D ≥ 3 →
      ¬ ∃ W : WeightsN N D ℂ, EqSystemN N D W := by
  sorry

end MonochromaticQuantumGraph
