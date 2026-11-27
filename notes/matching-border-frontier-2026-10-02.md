# A monomial degeneration barrier and a nonnegative GHZ fidelity gap

October 2, 2026. **Written argument with exact supporting checks; not
independently audited or Lean formalized. No literature-priority claim.**

This investigation separates a statement proved here using classical
matching theory from the stronger statement that would require a new
algebraic argument. It does not improve the matrix multiplication exponent
or resolve Strassen's conjectures. The unrestricted square-root production
rate problem also remains open.

For every finite loopless multigraph on an even number of vertices at least
four, its perfect-matching incidence tensor satisfies

\[
                    \underline Q_{\mathrm{mon}}(T_G)\le3.       \tag{1}
\]

Here monomial degeneration means coordinate deletions, permutations,
nonzero coordinate scalings and powers of a parameter in the **incidence
bases**. In particular, the maps do not mix incidence coordinates or merge
several coordinates into one. The bound is sharp at every even number of
vertices at least four. For bipartite graphs, it improves to two.

There is also an explicit consequence for all nonnegative endpoint-colored
sources, including maps that merge incidence coordinates. Write
\(P=(n-1)!!\). For even \(n\ge4\), target dimension \(d\ge4\), and
any nonzero matching output with nonnegative real source entries,

\[
               F_d\le1-\frac{1}{d(P^2+1)}.                    \tag{1a}
\]

In particular \(F_4\le903/904\) at six sites. The constant is not
claimed optimal. This is a fidelity ceiling independent of source norm
or production rate. Arbitrary complex sources are not covered by (1a).

The stronger question left unresolved is

\[
              \underline Q(T_G)\stackrel{?}{\le}3,             \tag{2}
\]

where arbitrary local linear maps depending on the parameter are allowed.
This is a proposed research question, not a claim that it is an established
named conjecture in the literature. Unlike the exact bound of two, (2)
does not follow from Krenn–Gu.

[Exact replay](../computations/matching-border-2026-10-02/verify.py):

```sh
python3 computations/matching-border-2026-10-02/verify.py
```

## 1. The polyhedral lemma

**Lemma.** Suppose a loopless multigraph on an even number \(n\ge4\) of
vertices has precisely \(r\) minimum-weight perfect matchings, for some
real edge weights. If these matchings are pairwise edge-disjoint, then
\(r\le3\).

Parallel edge occurrences remain distinct throughout. Delete edges outside
the union of the \(r\) minimum matchings. The graph is now \(r\)-regular,
has \(nr/2\) edges, and still has exactly those minimum matchings.

Suppose there is a counterexample with \(r\ge4\), and choose one with as
few vertices as possible, permitting multigraphs in this minimization.
Write the matchings as \(M_1,\ldots,M_r\), their common weight as \(L\),
and let

\[
             x=\frac1r\sum_{i=1}^r\chi^{M_i}=\frac1r\mathbf1.
\]

Edmonds' perfect-matching polytope theorem gives the description

\[
 x_e\ge0,\qquad x(\delta(v))=1,\qquad
 x(\delta(S))\ge1\quad (|S|\text{ odd}).                      \tag{3}
\]

If no nontrivial odd cut is tight at \(x\), then all inequalities other
than the vertex equations are strict there. Thus \(x\) is in the relative
interior of the whole perfect-matching polytope, whose dimension is at
least

\[
                 |E|-n=\frac{n(r-2)}2>r-1.                  \tag{4}
\]

The strict inequality holds for \(n\ge4,r\ge4\). But a linear functional
minimized at a relative-interior point is constant on the polytope. All its
vertices would therefore be precisely the \(r\) stated matchings, giving
dimension at most \(r-1\), a contradiction.

Consequently some odd cut \(\delta(S)\), with
\(3\le |S|\le n-3\), is tight. It has exactly \(r\) edge occurrences.
Each \(M_i\) crosses it once, on a different edge \(e_i\).

Contract the complement of \(S\) to one vertex, discarding its internal
edges. The resulting loopless multigraph has the smaller even order
\(|S|+1\ge4\), and the restrictions of \(M_1,\ldots,M_r\) still
partition its edges into perfect matchings. Give its internal edges their
old weights; give cut edge \(e_i\) its old weight plus

\[
                   c_i=w(M_i\cap E(V\setminus S)).
\]

Every contracted perfect matching uses exactly one cut edge \(e_i\).
Adjoining the fixed matching \(M_i\cap E(V\setminus S)\) lifts it to a
perfect matching of the old graph, with exactly the same weight. Its weight
is therefore at least \(L\). Equality is possible only for the restriction
of \(M_i\), because its lift must be one of the original minimum matchings
and the cut edge identifies which one. Thus the smaller graph is another
counterexample, contradicting minimality. This proves the lemma.

This proof needs only (3), not a classification of bricks or a conjecture
about perfect-matching counts.

## 2. Translation to monomial border subrank

Use the occurrence basis \(f_{v,e}\) at each vertex and set

\[
 T_G=\sum_{M\in\operatorname{PM}(G)}\bigotimes_v f_{v,M(v)}.
\]

A retained incidence coordinate gets a parameter exponent \(a_{v,e}\).
The exponent of a matching term is the sum of edge weights
\(w_e=a_{u,e}+a_{v,e}\), for \(e=uv\). Coordinate deletions simply
delete any edge with a deleted endpoint coordinate. Distinct surviving
matching terms cannot cancel: injective coordinate maps keep their tensor
coordinates distinct.

If the leading tensor is a diagonal of size \(r\), its terms are exactly
\(r\) minimum-weight matchings. They share no incidence coordinate at
any vertex, hence share no edge occurrence. The lemma gives \(r\le3\).
Laurent exponents, an overall power of the parameter, and fixed nonzero
coefficients do not change this argument.

For a bipartite graph, its perfect-matching polytope needs only
nonnegativity and vertex equations. After retaining the union of the
selected matchings, the same strictly positive point is already in its
relative interior. The vertex equations have rank at most \(n-1\), so
the dimension is at least \(n(r-2)/2+1>r-1\) whenever \(r\ge3,n\ge4\).
This proves the bipartite upper bound of two.

The exclusion of two vertices is essential: two vertices joined by \(r\)
parallel occurrences give a diagonal matrix of size \(r\).

## 3. Sharpness at every even size

Start with \(K_4\). Its three perfect matchings partition the six edges;
all have weight zero. Color each matching with its own color.

At a cubic vertex, replace that vertex by a triangle. Attach its three old
edges to the three new vertices, one per vertex. Color the internal edge
opposite port \(c\) with color \(c\). The three color classes remain
edge-disjoint perfect matchings.

Retain the old weights on external edges, put zero on the new internal
edges, and add a common large positive penalty \(K\) to the three port
edges. A perfect matching uses either one or three ports. One-port
matchings correspond exactly to old perfect matchings and gain weight
\(K\). Three-port matchings can be made strictly more expensive. For
example, if the old common minimum is \(L\),

\[
                       K=1+\sum_e|w_e|+|L|
\]

suffices. Thus exactly the three color matchings remain minimum-weight.
Each expansion adds two vertices. Assign edge weights to endpoint parameter
exponents, and subtract the common minimum as an overall tensor exponent.
The leading tensor is precisely \(I_3\).

This proves sharpness for every even \(n\ge4\). The replay checks the
construction from four through eighteen vertices, using exact integer
weights and enumerating every perfect matching of each constructed graph.
The induction, rather than that enumeration, establishes the all-size claim.

For \(n\ge6\), Krenn–Gu additionally gives ordinary subrank two for
these examples. Their local dimensions are three, so their unrestricted
border subrank and asymptotic subrank are also three. The usual passage
from degeneration to asymptotic restriction is standard tensor theory.

## 3a. A fidelity ceiling for every nonnegative source

Let all entries of all \(A_{uv}\in\mathbb R^{d\times d}\) be
nonnegative, with \(d\ge4\). Put

\[
 H=\lambda\Delta_d+E,\quad
 \lambda=\frac1d\sum_{c=1}^d\tau_c,\quad
 \tau_c=H(c,\ldots,c),\quad E\perp\Delta_d.
\]

There are \(P=(n-1)!!\) underlying perfect matchings. If all
\(\tau_c>0\), choose for each color a pure matching whose positive
product \(p_c\) is at least \(\tau_c/P\). Treat different colors on
the same vertex pair as distinct edge occurrences. These \(d\) selected
matchings are edge-disjoint in the resulting colored multigraph.

Keep only their edge occurrences. On an edge from the selected color-\(c\)
matching, divide its weight by \(p_c^{1/m}\), where \(m=n/2\). Every
selected matching now has product one. Applying the lemma to minus the
logarithms of these positive weights proves that some additional matching
has product at least one: otherwise the selected \(d\ge4\) matchings
would be precisely all minimum-weight matchings.

If this extra matching uses \(k_c\) edges of color \(c\), undoing the
rescaling gives its original weight at least

\[
                \prod_c p_c^{k_c/m}\ge\min_c p_c,
 \qquad \sum_c k_c=m.
\]

It has a mixed output word. Indeed, at each vertex exactly one retained
edge has a given color, so a pure-color perfect matching must be the
selected matching of that color. Nonnegativity prevents cancellation of
the extra matching's contribution in the full source, including any
additional endpoint-bicolored edges. Hence

\[
                       \|E_{\rm mixed}\|_2\ge\frac{u}{P},
                 \qquad u=\min_c\tau_c.                    \tag{7}
\]

If \(u=0\), (7) is trivially true. The pure-coordinate error independently
satisfies

\[
                  \|E_{\rm pure}\|_2^2
                    \ge\frac d{d-1}(\lambda-u)^2.
\]

To see this, fix a coordinate equal to \(u\); the other \(d-1\)
deviations sum to \(\lambda-u\), and apply Cauchy--Schwarz. Therefore

\[
 \|E\|_2^2\ge\frac d{d-1}(\lambda-u)^2+\frac{u^2}{P^2}
             \ge\frac{\lambda^2}{P^2+(d-1)/d}.                \tag{8}
\]

Substituting in \(F_d=d\lambda^2/(d\lambda^2+\|E\|_2^2)\)
proves (1a). If \(\lambda=0\), the fidelity is zero and the conclusion
is immediate for nonzero output.

This argument allows arbitrary nonnegative endpoint-bicolored entries;
it does not assume the source is diagonal. Its use of nonnegativity is
essential precisely in passing from an extra matching to a lower bound
on an output coefficient. The replay checks the product certificate and
the full fidelity inequality on deterministic integer fixtures. It does
not purport to test all nonnegative sources; (7)--(8) supply the proof.

## 4. A smaller unresolved test: the complete six-site tensor

For the previously studied \(T=T_{K_6}\in(\mathbb C^5)^{\otimes6}\),
the results now give

\[
 \begin{array}{c|c}
 \text{quantity}&\text{established value or bounds}\hline
 Q(T)&2\quad\text{(Krenn--Gu)}\\
 \underline Q_{\mathrm{mon}}(T)&3\\
 \underline Q(T)&3\le\underline Q(T)\le4\\
 \widetilde Q(T)&\sqrt{14}\le\widetilde Q(T)\le5
 \end{array}
\]

For the monomial lower bound, retain the triangular-prism subgraph of
\(K_6\) and use its one-port degeneration. The six-site monomial upper
bound also has a short finite certificate: every four edge-disjoint
matchings cover an octahedral graph with eight perfect matchings. The
uniform average of those eight equals the average of the selected four.
Hence if the four are minimum-weight, so are the other four. Likewise a
five-matching factorization has the same average as all fifteen matchings
of \(K_6\). The replay checks all 30 and 6 respective families with exact
rational arithmetic.

The unrestricted upper bound four uses a separate classical invariant
theory argument. Every one-party reduced matrix of normalized \(T\) is
\(I_5/5\), so its projective orbit under \(SL_5^6\) is polystable by
Kempf--Ness. The same holds for \(I_5\). A projective orbit closure cannot
contain a different polystable orbit. Projective \(GL\) and \(SL\)
orbits coincide here. Therefore a degeneration \(T\rightsquigarrow I_5\)
would force their local invertible equivalence. This is impossible: the
\(01\mid2345\) flattening of \(T\) has rank thirteen, while that of
\(I_5\) has rank five. Both the reduced matrices and the rank thirteen
statement have exact combinatorial checks in the replay.

This argument is an application of known invariant theory and does not
use the new Krenn proof. It leaves the decisive test
\(\underline Q(T_{K_6})=3\) versus \(4\) open.

## 5. One plausible invariant fails, explicitly

For an even number of tensor factors, antisymmetrizing \(r\) copies in
every factor defines the polynomial covariant

\[
 \mathcal A_r(T)\in\bigotimes_v\Lambda^r V_v.
\]

It is equivariant under arbitrary local maps and does not vanish on
\(I_r\). Vanishing would therefore obstruct even a border \(I_r\).

For \(T_{K_6}\), however, an exact expansion gives

\[
                         \mathcal A_4(T)=-48T^*,             \tag{5}
\]

after the Hodge identification \(\Lambda^4\mathbb C^5\simeq
(\mathbb C^5)^*\) in the ordered incidence bases. The dual here is the
basis-dual tensor with the same fifteen support terms. Each of its fifteen
coordinates receives two unordered four-matching contributions of sign
minus, and ordering the four copies supplies \(4!\). The products of
the six Hodge signs are positive. Thus (5) is nonzero: this invariant
cannot exclude a four-term diagonal limit. The corresponding top
degree-five scalar is \(-720\), from six factorization contributions
and \(5!\) orderings.

In particular, some restrictions to four-dimensional spaces are
\(SL_4^6\)-semistable, since their degree-four alternating invariant is
nonzero. A strategy asserting that *every* four-dimensional restriction
is unstable is therefore false. Semistability by itself does not establish
a degeneration to \(I_4\).

## 6. What would constitute the bigger advance

The monomial theorem treats all graph sizes and parallel multiplicities,
but does not control cancellation created by mixing local coordinates.
Extending it to (2), or constructing a verified counterexample, is the
concrete next question. It concerns orbit closures rather than exact
solutions and genuinely survives a limiting process. The all-orders
reflection proof must acquire new content to answer it; merely restating
its exact-subrank corollary will not suffice.

For a fixed number of sites this question has a finite universal instance.
Let \(K_n^{(4)}\) have four distinct parallel edge occurrences on each
vertex pair. Every complex four-color source block has rank at most four,
so it can be written as a sum of four endpoint-vector products. Assigning
these vectors to the incidence columns shows that every four-color
matching output is a local restriction of \(T_{K_n^{(4)}}\). Conversely,
every such restriction is a four-color matching output. Consequently

\[
 I_4\in\overline{\{H_n(A):A_{uv}\in\mathbb C^{4\times4}\}}
 \quad\Longleftrightarrow\quad
 \underline Q(T_{K_n^{(4)}})\ge4.                              \tag{6}
\]

Closures can be taken in the Euclidean or Zariski topology over
\(\mathbb C\): the image is constructible. No continuous choice of the
rank factorization is needed for this equality of sets and their closures.
At six sites, the universal tensor has local dimension twenty, and the
source parameterization has 240 complex entries. The dimension-five
tensor \(T_{K_6}\) is a smaller test; settling it alone does not settle
the universal twenty-dimensional instance. An affirmative obstruction
in (6) would supply a polynomial in output coordinates vanishing on all
four-color matching outputs but not on \(I_4\). The existing \(I_3\)
degeneration proves that no analogous separating polynomial exists for
the three-color target.

Even a positive answer to (2) would not bound tensor powers: the existing
certificate \(Q(T_{K_6}^{\boxtimes2})\ge14\) already forbids that
inference. A connection to fast matrix multiplication would still need an
additional argument that handles powers and the cost of constructing the
intermediate tensor. Neither is supplied here.

The original quantitative audit found no new unrestricted rate theorem.
The best exponent recorded in the existing rate project remains \(1/14\)
at six sites; the desired square-root law remains unproved.
The new nonnegative fidelity ceiling concerns targets of dimension at
least four, a different regime from that three-color rate problem.

## 7. Literature and priority audit

The matching-polytope input is classical, and the border-subrank viewpoint
is established. Targeted searches did not identify the precise universal
monomial statement (1), but that is not evidence sufficient to claim
priority. In particular, recent work studies much stronger counting
statements for minimum-odd-cut-respecting perfect matchings in regular
graphs; our argument belongs near that theory.

The 2026 paper cited below also explicitly gives an unbounded family of
cubic graphs, called staircases, with exactly three perfect matchings
meeting every minimum odd cut once. Thus the sharp three-versus-four
threshold in the matching-polytope argument has substantial prior
combinatorial context. The restricted theorem should be presented as a
tensor application of that established framework, not as evidence that
the new Krenn proof has already solved a broader problem.

- Jack Edmonds, [*Maximum Matching and a Polyhedron With 0,1-Vertices*
  (1965)](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf),
  the polyhedral input to the proof.
- Ruiz-Gonzalez et al., [*Digital Discovery of 100 diverse Quantum
  Experiments with PyTheus*](https://arxiv.org/abs/2210.09980), whose Figure 2
  already exhibits the asymptotic six-party three-dimensional GHZ
  construction. Three-dimensional approximation is established prior work.
- Abdi, Cornuéjols, Dadush, Dalirrooyfard,
  [*Lower bounds for cube-ideal set-systems* (2026)](https://doi.org/10.1112/plms.70199),
  including exponential lower bounds for the number of perfect matchings
  meeting every minimum odd cut once in an \(r\)-graph for fixed \(r\ge4\).
  This is relevant prior work, not a consequence claimed here.
- Bürgisser and Ikenmeyer, [*Geometric Complexity Theory and Tensor Rank*](https://arxiv.org/abs/1011.1350),
  for polystability and orbit-closure methods in tensor complexity.
- Biaggi, Chang, Draisma, Rupniewski,
  [*Border subrank via a generalised Hilbert--Mumford criterion*](https://arxiv.org/abs/2402.10674),
  Advances in Mathematics 461 (2025), for the general degeneration problem.
- Chang, Gesmundo, Zuiddam,
  [*Border subrank of higher order tensors and algebras* (2026)](https://arxiv.org/abs/2604.19872),
  for current higher-order border-subrank methods and their limitations.

These connections do not establish progress on a major named open problem.
They isolate a mathematically precise extension and demonstrate both a
general restricted theorem and a failed candidate obstruction.
