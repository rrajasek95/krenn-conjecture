> **Expository edition.** This page is an editorially polished rendering of
> [`proofs/partial-results/six-site-arbitrary-complex-obstruction.md`](six-site-arbitrary-complex-obstruction.md),
> the canonical artifact, which remains byte-frozen as the pin target of the
> verification chain. The mathematical content is identical; only structure,
> prose, and rendering were changed. On any discrepancy the canonical file governs.

# The arbitrary-complex six-site obstruction

**Theorem A of the descent program. Status: [P] — proved, with exact
checkers and independent re-audit.**

In the notation of [`PROOF-SKETCH.md`](../../PROOF-SKETCH.md) §1: a
*bicoloured weighting* of $K_6$ in three colours assigns a complex weight
$w_{uv}(i,j)$ to each edge $uv$ and each ordered colour pair
$(i,j)\in\{0,1,2\}^2$, a *word* is a vertex colouring
$c\in\{0,1,2\}^6$, and

$$\Phi(c)\;=\;\sum_{M\in\mathcal M(K_6)}\ \prod_{uv\in M}w_{uv}\bigl(c(u),c(v)\bigr)$$

is the total amplitude of the word $c$, summed over the fifteen perfect
matchings of $K_6$. This note proves:

> **Theorem A (six-site obstruction).** No bicoloured complex weighting
> of $K_6$ satisfies the ternary GHZ system $\Phi(c)=1$ for every
> constant word $c$ and $\Phi(c)=0$ for every non-constant word.

**Role.** This is the base case of the descent program of
[`PROOF-SKETCH.md`](../../PROOF-SKETCH.md) §3. Clean-pair descent (Theorem B
there) removes two sites at a time from a minimal counterexample, so the
descent must terminate at $n=6$; the theorem above is the contradiction
that closes the induction. Nothing in the theorem is conditional on the
open part of the program.

**Form used here.** The body works in the equivalent *aggregate-matrix*
formulation, in which the nine weights on an edge are collected into one
$3\times3$ matrix and the system becomes a single tensor equation
(Theorem 1.1 of Section 1). Section 2 proves the dictionary between the
two formulations, in the generality of decorated multigraphs with
arbitrary parallel sources. The classification into nineteen rank types
is Section 3, the per-type refutations are Section 5, and the
verification instructions and scope caveats are Section 6.

**Audit provenance.** The theorem is certified by the exact checkers
listed in Section 6 and has been independently re-audited from scratch —
a fresh re-encoding of the finite content, byte-identical CNF digests,
and a hand re-derivation of the nineteen-type census — under the
supersession records `SUPERSESSION-2026-08-01-01` and
`SUPERSESSION-2026-08-01-03` of
[`certification/SUPERSESSIONS.md`](../../certification/SUPERSESSIONS.md),
with the audit report in
[`certification/audits/SUPERSESSION-2026-08-01-03.md`](../../certification/audits/SUPERSESSION-2026-08-01-03.md).
It is corroborated by the Lean 4 certificate of the normalized six-site
fiber (`eqSystem6_no_solution_d3` over $\mathbb C$), formal-conjectures
pull request #4610 (2026), developed independently and concurrently,
which reaches the same conclusion through a different decomposition —
support orbits rather than rank strata; the comparison of the two
statements is recorded in
[`notes/external-six-site-lean-certificate.md`](../../notes/external-six-site-lean-certificate.md).
The solver-free full-column anchor lemma of formal-conjectures pull
request #4661 (2026) subsumes the forced-incidence step that both
developments use.

## 1. Statement

Let $V_v=\mathbb C^3$, with basis $e_0,e_1,e_2$, for six named vertices
$v\in B$. Give every unordered pair $uv$ an arbitrary endpoint-ordered
matrix

$$A_{uv}\in V_u\otimes V_v$$

(the matrix may be zero), and put

$$H_6(A)=\sum_{M\in\mathrm{PM}(B)}\ \bigotimes_{uv\in M}A_{uv}. \qquad (1)$$

Here $\mathrm{PM}(B)$ is the set of the fifteen perfect matchings of the
complete graph on $B$.

**Theorem 1.1.** There is no collection of complex matrices $(A_{uv})$
such that

$$H_6(A)=\Delta_{6,3}:=\sum_{c=0}^2e_c^{\otimes6}. \qquad (2)$$

Consequently, a decorated degree-two source on six output vertices cannot
be monochromatic with three or more colors.

This note assembles the proof and makes its finite boundary explicit.
Each rank stratum is closed by a companion proof note, cited at the point
of use in Section 5; the algebraic and finite lemmas those companions
rely on are proved there or in the working notes they cite, all of which
are named below. No genericity, positivity, or restriction on the number
of parallel sources is used.

## 2. Exact passage from decorated sources to aggregate matrices

The physical data is a decorated graph $G$: a collection of *sources*,
each source $a$ having two neighbouring vertices, a color at each of its
two endpoints, and a complex weight $w(a)$. Several sources may share the
same unordered neighbour pair. For a source $a$ with neighbours $u,v$,
endpoint colors $i,j$, and weight $w(a)$, form

$$w(a)\,e_i^{(u)}\otimes e_j^{(v)}.$$

Sum these tensors over all sources with the same unordered neighbour
pair, retaining the endpoint order:

$$A_{uv}=\sum_{a\,:\,N(a)=\{u,v\}}w(a)\,e_{k(a,u)}^{(u)}\otimes e_{k(a,v)}^{(v)}, \qquad (3)$$

where $N(a)$ is the neighbour pair of $a$ and $k(a,u)$ is the color that
$a$ carries at its endpoint $u$.

Expanding one factor from $(3)$ on every edge of a perfect matching gives
exactly one choice of a source above each matched pair. Such choices are
in bijection with consistent source subsets. Therefore the coefficient of
$e_{c(0)}\otimes\cdots\otimes e_{c(5)}$ in $(1)$ is $w_G(c)$: the total
weight of the word $c$ in the decorated graph $G$, written $\Phi(c)$ in
the notation of [`PROOF-SKETCH.md`](../../PROOF-SKETCH.md) §1. This proves
the aggregate formulation even with parallel sources, asymmetric endpoint
colors, zero weights, and cancellations among sources on the same pair.

If the original palette has $q\ge3$ colors, monochromaticity says that
$w_G(c)=0$ at every mixed word $c$ — that is, at every non-constant one —
and that the constant coefficients are some nonzero amplitudes
$\lambda_0,\dots,\lambda_{q-1}$; it does *not* say they are equal. Choose
any three colors and project every local color space onto their
coordinate span. Applying the six projections to $(1)$ merely replaces
every $A_{uv}$ by another arbitrary $3\times3$ matrix, and applying them
to the target leaves $\sum_{c\in S}\lambda_ce_c^{\otimes6}$ over the
three chosen colors $S$.

One diagonal rescaling removes the amplitudes. Pick $\mu_c$ with
$\mu_c^6=\lambda_c^{-1}$, which exists over $\mathbb C$, and apply
$e_c\mapsto\mu_ce_c$ at all six vertices. The target becomes exactly
$\Delta_{6,3}$, while $A_{uv}$ becomes $DA_{uv}D$ with
$D=\mathrm{diag}(\mu_c)$; since $D$ is invertible this is again an
arbitrary matrix. Thus Theorem 1.1 rules out every palette of size at
least three.

## 3. The rank-defect graph and its nineteen types

Assume $(2)$ for a contradiction. Split the fifteen pairs according to
the rank of their aggregate matrix:

```math
\begin{aligned}
R&=\{uv:\mathrm{rank}\,A_{uv}=1\},\\
F&=\{uv:\mathrm{rank}\,A_{uv}\ne1\}.
\end{aligned}
\qquad (4)
```

Thus $R$ contains precisely the nonzero rank-one matrices, while $F$ — the
*rank-defect* graph — contains both zero matrices and matrices of rank at
least two. Write $d_R(v)$ and $d_F(v)$ for the degree of a vertex $v$ in
$R$ and in $F$.

The forced incident-edge theorem of
[`slice-cover.md`](../../notes/slice-cover.md) applies at every ordered
vertex/color pair. It says that for every $v$ and $c\in\{0,1,2\}$ there
is an active incident pair $vu$ of rank one whose factor at $u$ is a
nonzero multiple of $e_c$. The three witnesses at a fixed $v$ are
distinct, because one rank-one endpoint factor cannot have two different
coordinate image lines. Hence

$$d_R(v)\ge3,\qquad d_F(v)\le2 \qquad (5)$$

for every vertex. In particular

$$0\le|F|\le6. \qquad (6)$$

Every graph of maximum degree two is a disjoint union of paths and
cycles. On six vertices, its isomorphism types in the seven possible edge
counts are those of Table 1.

**Table 1. The nineteen defect types.** $P_k$ is a path on $k$ vertices
($P_1$ an isolated vertex), $C_k$ a cycle on $k$ vertices, and $\sqcup$
disjoint union.

| $\lvert F\rvert$ | isomorphism types of $F$ | count |
|---|---|---|
| $0$ | $6P_1$ | 1 |
| $1$ | $P_2\sqcup4P_1$ | 1 |
| $2$ | $2P_2\sqcup2P_1$, $P_3\sqcup3P_1$ | 2 |
| $3$ | $3P_2$, $P_3\sqcup P_2\sqcup P_1$, $P_4\sqcup2P_1$, $C_3\sqcup3P_1$ | 4 |
| $4$ | $P_5\sqcup P_1$, $P_4\sqcup P_2$, $P_3\sqcup P_3$, $C_3\sqcup P_2\sqcup P_1$, $C_4\sqcup2P_1$ | 5 |
| $5$ | $P_6$, $C_3\sqcup P_3$, $C_4\sqcup P_2$, $C_5\sqcup P_1$ | 4 |
| $6$ | $C_6$, $C_3\sqcup C_3$ | 2 |

Three representative types, drawn on the six sites (solid edges are
the defect edges of $F$; isolated vertices are defect-free):

```mermaid
flowchart LR
    subgraph s3 ["C3 ⊔ C3   (|F| = 6)"]
    u1(( 1 )) --- u2(( 2 )) --- u3(( 3 )) --- u1
    u4(( 4 )) --- u5(( 5 )) --- u6(( 6 )) --- u4
    end
    subgraph s2 ["C4 ⊔ 2P1   (|F| = 4)"]
    v1(( 1 )) --- v2(( 2 )) --- v3(( 3 )) --- v4(( 4 )) --- v1
    v5(( 5 ))
    v6(( 6 ))
    end
    subgraph s1 ["P2 ⊔ 4P1   (|F| = 1)"]
    w1(( 1 )) --- w2(( 2 ))
    w3(( 3 ))
    w4(( 4 ))
    w5(( 5 ))
    w6(( 6 ))
    end
```

It remains to exclude exactly these nineteen graph types.

## 4. Exact support principles

All finite strata use the following one-sided support consequences of
$(2)$. They are valid over $\mathbb C$, despite arbitrary cancellation.
Throughout, the *support* of a matrix or of a factor is its set of
entries permitted to be nonzero, and a *support chart* is a choice of
support for every block; the *fiber* of a word is the set of supported
perfect-matching terms contributing to that word's coefficient.

1. A nonzero rank-one block has independent nonempty endpoint supports,
   and its matrix support is their Cartesian product.
2. A nonzero matrix of rank at least two contains two supported entries
   in distinct rows and distinct columns. An $F$-block is allowed instead
   to be identically zero.
3. Every constant-color coefficient has at least one supported perfect
   matching, because its value is one.
4. A mixed coefficient has either zero or at least two supported perfect
   matchings. If it had exactly one, its value would be one nonzero
   monomial and could not be zero.
5. The three directed coordinate anchors at every vertex — the three
   forced rank-one incidences of distinct opposite-endpoint colors — are
   imposed exactly as supplied by $(5)$.
6. In the $|F|\le3$ formulas an active $F$-block additionally carries a
   *minor witness*. Its rank is at least two, so one of its nine
   $2\times2$ minors is nonzero; an auxiliary variable records which one,
   and the only condition imposed is the necessary one that at least one
   of that minor's two diagonal products be supported
   (`add_minor_witnesses` in
   `computations/verify_f3_toric_obstruction.py`). Any realization
   extends to a satisfying assignment of these variables, so they add no
   strength beyond rank at least two.

The Boolean formulas in the cited audits encode only these necessary
conditions, plus separately proved exact Laurent implications and the
lex-leader symmetry constraints, which cannot delete the
lexicographically least member of any support orbit. Thus UNSAT of any
such formula excludes every complex realization mapping to it; SAT is
never interpreted as a realization. We say a type is *support-UNSAT* when
its support formula alone is unsatisfiable, with no further algebraic
input.

Two elementary algebraic implications recur. First, if a mixed
coefficient has exactly two supported terms $m_1,m_2$, its equation is
$m_1+m_2=0$. Four such equations arranged as the corners of a
two-by-two entry rectangle force the corresponding matrix minor to
vanish, provided all divided factors are supported. Second, multiplying
every term of a coefficient fiber by one common nonzero Laurent monomial
— a *translation* of that fiber — preserves whether its sum vanishes.
Hence a mixed zero fiber cannot be a translated copy of a nonzero
constant fiber, nor can one mixed zero fiber be a translated copy of all
but one term of another mixed zero fiber. These statements concern exact
finite fiber supports and make no termwise claim about a fiber with
additional terms.

The checker implements the second implication in its multi-source form,
stated in Section 4 of
[`low-rank-graph-laurent-obstruction.md`](low-rank-graph-laurent-obstruction.md):
if translated copies of several *pairwise disjoint* mixed zero fibers
cover a constant fiber, they force its coefficient — which is one — to
vanish, and if they cover all but one term of a mixed fiber, they leave a
single nonzero Laurent monomial equal to zero. The one-source statement
above is the case of a single cover block. In the shipped certificate all
79 transfer records have exactly one source, so the multi-source case is
dormant; it is recorded here because `audit_transfer` in
`computations/certify_low_rank_graph_laurent.py` would accept it.

## 5. Exhaustion of the rank strata

The proof's shape, stratum by stratum (every branch ends refuted):

```mermaid
flowchart TD
    H["hypothetical ternary solution on six sites"] --> F["rank-defect graph F (19 types, Table 1)"]
    F --> A["|F| &le; 3 nontriangle (7 types): lattice + sign classes"]
    F --> B["C3 &#8852; 3P1: triangle rigidity"]
    F --> C["|F| = 4 (5 types): translated fibres, rectangle minors"]
    F --> D["|F| = 5 (4 types): support-UNSAT + transfers"]
    F --> E["|F| = 6 (2 types): zero defect budget, orbit UNSAT"]
    A --> X["contradiction"]
    B --> X
    C --> X
    D --> X
    E --> X
    classDef bad fill:#ffe3e3,stroke:#c92a2a,color:#000
    class X bad
```

Each stratum of Table 1 is closed by a companion proof note:

| stratum | types | closed in | method |
|---|---|---|---|
| $\lvert F\rvert\le3$, nontriangle | 7 | [`low-rank-graph-laurent-obstruction.md`](low-rank-graph-laurent-obstruction.md) | primitive binomial lattice, signed multiplicity classes |
| $C_3\sqcup3P_1$ | 1 | [`exceptional-triangle-obstruction.md`](exceptional-triangle-obstruction.md) | color-sensitive stabilizer, triangle rigidity |
| $\lvert F\rvert=4$ | 5 | [`four-edge-rank-graph-obstruction.md`](four-edge-rank-graph-obstruction.md) | translated-fiber closure, rectangle minors |
| $\lvert F\rvert=5$ | 4 | [`five-edge-rank-graph-obstruction.md`](five-edge-rank-graph-obstruction.md) | support-UNSAT, rectangles, cancellation transfers |
| $\lvert F\rvert=6$ | 2 | [`saturated-rank-graph-obstruction.md`](saturated-rank-graph-obstruction.md) | zero-defect budget, rectangles, orbit UNSAT |

### 5.1 Four, five, and six defect edges

[`four-edge-rank-graph-obstruction.md`](four-edge-rank-graph-obstruction.md)
excludes all five $|F|=4$ types. After exact translated-fiber closure,
each surviving support chart has an active $F$-edge whose supported
two-by-two rectangles all occur in exact binomial coefficient rectangles.
Every supported minor of that edge is therefore zero, contradicting its
rank at least two. One type is already support-UNSAT.

[`five-edge-rank-graph-obstruction.md`](five-edge-rank-graph-obstruction.md)
excludes all four $|F|=5$ types. The two disconnected-cycle types are
support-UNSAT. In the $P_6$ type, support propagation forces all five
exceptional matrices active and all forty-five entries nonzero; exact
free rectangles force every two-by-two minor to vanish, by the rectangle
implication of Section 4. In the $C_4\sqcup P_2$ type, a persistent
504-clause semantic certificate uses only the two translated-fiber
implications stated above.

[`saturated-rank-graph-obstruction.md`](saturated-rank-graph-obstruction.md)
excludes both $|F|=6$ types. Both arguments start from a strengthening of
$(5)$ that is proved by the defect budget of
[`six-vertex-rank-graph.md`](../../notes/six-vertex-rank-graph.md). Orient an
incidence at $v$ across $vu$ and call it a *defect* when the factor at
the opposite endpoint $u$ is noncoordinate. The forced incident-edge
theorem supplies three coordinate outgoing incidences of distinct colors
at every vertex, so at most $d_R(v)-3=2-d_F(v)$ incidences leaving $v$
are defects, and the total number $D$ of directed defects satisfies
$D\le\sum_v(2-d_F(v))=12-2|F|$. Since every non-basis edge of $R$
consumes at least one defect and $|R|=15-|F|$, the number of basis edges
is at least $|R|-D\ge3+|F|$.

At $|F|=6$ the budget already gives $D\le12-12=0$, so there are no
defects at all: every one of the nine edges of $R$ is a nonzero
coordinate-tensor-coordinate basis tensor, its two endpoint colors
possibly differing, and at every vertex the three opposite endpoint
colors are $0,1,2$ in some order. In the $C_6$ type, all fifty-four
exceptional entries are forced nonzero and free coefficient rectangles
again annihilate every minor. In the $C_3\sqcup C_3$ type, the support
relaxation that allows each internal matrix *either* to vanish *or* to
have rank at least two is UNSAT on all 134 asymmetric anchor-color
orbits, under two independent SAT backends; 56 of those orbits are
already refuted by an empty clause at construction, where a constant
coloring admits no compatible perfect matching at all. Because the zero
alternative is inside the audited formula, this branch uses no separate
argument excluding a zero internal matrix.

### 5.2 Zero through three defect edges

The seven nontriangle types with $|F|\le3$ are excluded by
[`low-rank-graph-laurent-obstruction.md`](low-rank-graph-laurent-obstruction.md).
On a fixed support torus, every exact two-term mixed fiber gives a
primitive binomial relation $x^d=-1$. The audit selects independent
relations only when an explicitly checked coordinate minor has
determinant $\pm1$, so their integer lattice is saturated. In any further
mixed fiber, terms are grouped modulo this lattice and their exact signed
multiplicities are computed. A unique nonzero signed class is impossible
in characteristic zero. Three of the seven types — $P_3\sqcup3P_1$,
$P_2\sqcup4P_1$ and the empty graph $6P_1$ — each also use one explicitly
checked pair of translated trinomials. Persistent semantic bundles
reconstruct every lattice, unimodular minor, parity, exact fiber, and
learned clause before resolving the final Boolean formula.

The remaining type $C_3\sqcup3P_1$ is excluded by
[`exceptional-triangle-obstruction.md`](exceptional-triangle-obstruction.md).
A color-sensitive stabilizer either leaves at most two edge-partition
terms, contradicting partition rank three, or isolates the three
exceptional triangle terms. Equality in the resulting three-term
decomposition of the diagonal tensor forces each exceptional block to be
a coordinate rank-one matrix, contrary to its membership in $F$. The
finite support audit has 32 semantic orbit blocks: 3 partition-rank and
29 triangle-rigidity blocks.

Together these arguments exclude every row of Table 1, contradicting
$(2)$ and proving Theorem 1.1.

## 6. Verification and reproducibility boundary

### 6.1 The hand part and the certified part

The hand part of the proof consists of aggregation, forced anchors, the
defect budget, graph enumeration, rectangle and Laurent implications, the
primitive lattice lemma, and exceptional-triangle rigidity. The finite
supplements enumerate support charts and certify propositional
exhaustion.

The forced-anchor step is proved by hand in
[`slice-cover.md`](../../notes/slice-cover.md), and nothing in Theorem 1.1
depends on a machine check of it. Because that proof is
field-independent, its three-term step admits an exhaustive confirmation
over small finite fields, which is a separate supplementary run:

```text
python computations/verify_slice_cover_three_term_step.py
```

### 6.2 Entry points

The main entry points are

```text
python computations/verify_f4_support_obstruction.py
python computations/search_f5_support_sat.py
python computations/certify_f5_c4_p2_transfers.py
python computations/verify_saturated_rank_graph_obstruction.py
python computations/certify_low_rank_graph_laurent.py
python computations/verify_color_sensitive_support_obstruction.py --only C3+3P1
python computations/certify_exceptional_triangle_obstruction.py
```

The $|F|=5$ row needs both of its scripts.
`search_f5_support_sat.py` is the only entry point that carries the
$P_6$, $C_3\sqcup P_3$ and $C_5\sqcup P_1$ types: it reports the two
disconnected-cycle types support-UNSAT, forces all forty-five $P_6$
entries and certifies their rectangle queries, and then eliminates the
$C_4\sqcup P_2$ support survivors with the 504 cancellation-transfer
clauses. `certify_f5_c4_p2_transfers.py` is a replay of that last step
only: its transfer list is hardcoded and it says nothing about the other
three types. Likewise, the $C_3\sqcup3P_1$ row is decided by
`verify_color_sensitive_support_obstruction.py`, which builds the
color-sensitive stabilizer/partition-rank support audit and resolves its
CNF; `certify_exceptional_triangle_obstruction.py` replays the resulting
32-block semantic certificate.

The low-rank wrapper

```text
python computations/verify_low_rank_graph_laurent_obstruction.py
```

independently regenerates the eight $|F|\le3$ searches. The persistent
certificates record exact semantics rather than trusting a sequence of
SAT models.

### 6.3 Optional resolution-level replay

The certificate replay above ends with the named support certificate for
the exceptional triangle. A resolution-level DRUP proof of the same CNF
is optional and is not stored in the repository, because `*.drup` is
gitignored. Regenerate the pair and check it with

```text
python computations/certify_exceptional_triangle_obstruction.py \
  --proof-prefix computations/exceptional_triangle_support
python computations/verify_drup_certificate.py \
  computations/exceptional_triangle_support.cnf \
  computations/exceptional_triangle_support.drup
```

The `--proof-prefix` run rewrites `exceptional_triangle_support.cnf` and
emits the deletion-free DRUP file beside it; on the reference run both
reproduce the SHA-256 digests recorded in
[`exceptional-triangle-obstruction.md`](exceptional-triangle-obstruction.md)
byte for byte.

### 6.4 Scope: the floating-point boundary

The floating-point boundary needs stating precisely rather than by
exclusion. Two of the searched cut families in
`computations/verify_f3_toric_obstruction.py` *propose* their integer
certificates with `scipy.optimize.milp`: the toric minor-witness family,
counted as `toric_rank_cuts`, and the general odd-binomial family,
counted inside `odd_cuts`. A proposal is never trusted; it is
re-multiplied over the integers, and its exponent identity and sign
parity re-checked, before any clause is added.

In the recorded runs neither family contributes a clause at all: the
wrapper asserts `toric_rank_cuts=0`, `odd_cuts=0`, and `support_cuts=0`
on the terminal line of every Laurent case, and the certificate generator
asserts those three together with `generalized_cuts=0`. The replay entry
point `certify_low_rank_graph_laurent.py` never reaches either routine:
importing the module still loads NumPy and SciPy, but no code path in the
replay calls a proposal routine. It rebuilds the CNF, checks its SHA-256
digest, and re-verifies every named Laurent record with SymPy rationals
and Python integers.

So no floating-point value enters any accepted step of Theorem 1.1, and
no finite-field specialization, generic matrix choice, or positivity
assumption is used anywhere in it.
