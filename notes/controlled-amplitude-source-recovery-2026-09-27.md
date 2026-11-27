# Source recovery from a controlled mean amplitude

Research note, 2026-09-27. Written all-orders proofs with exact rational
reconstruction and a separate computational audit. Not Lean formalized or
independently peer reviewed. The Krenn–Gu manuscript is unchanged.

## 1. Result and experimental assumption

The first three labelled response layers suffice to reconstruct a generic
source from a fixed, quadratically sized list of product-coordinate probes.
Polynomial interpolation supplies those layers if a known amplitude can
scale every mean while leaving the covariance fixed. This yields a global
rational inverse at **every order n >= 4, even or odd**. With several mean
settings and common covariance, it also recovers the span of the observed
global mean vectors by rational operations.

The additional control is an explicit hypothesis: the available family is

$$
T(t)=F(t\mu,R),                                      \tag{1}
$$

where the amplitude $t$ is known, the mean $\mu$ is unknown, and the covariance
$R$ is unchanged throughout a sweep. For real Gaussian variables this
describes changing their deterministic means while holding their
fluctuations fixed. Ordinary attenuation generally changes covariance too
and does not supply (1). No implementation of this control is proposed here.

For local dimension three the protocol uses

$$
Q_n=4n^2-2n+1
\quad\hbox{probes at each of}\quad
\lfloor n/2\rfloor+1\quad\hbox{amplitudes}.             \tag{2}
$$

Every probe is a product of one coordinate covector at **every** site.
These are full-order cross moments, not access to ordinary first and
second moments. Probe selection is fixed before the source is known.
The inverse uses polynomially many field operations; no full tensor is
constructed. This is a constructive compressed protocol with an extra
control. Efficient global inversion from a small set of measurements of
**one fixed tensor** remains open in the earlier
[product-measurement program](product-measurement-source-recovery-2026-09-27.md).

## 2. Model, layers, and fixed probes

Let the sites be $0,\ldots,n-1$, with vector space $\mathbb C^3$ and fixed
basis $e_0,e_1,e_2$ at each site. A source consists of mean vectors
$\mu_i\in\mathbb C^3$ and edge blocks
$R_{ij}\in\mathbb C^3\otimes\mathbb C^3$, for $i<j$.
Their coordinates are denoted $R_{ij}[a,b]$; reversing the site indices
means transposing the block. No Hermitian conjugation is used.
Only cross-site covariance blocks are recovered. Within-site covariance
does not occur in these observations and is unobservable here.

A **matching** is a set of pairwise vertex-disjoint edges. For a coordinate
word $w=(w_0,\ldots,w_{n-1})\in\{0,1,2\}^n$, define its $k$-edge layer by

$$
E_k(w)=\sum_{\substack{M\text{ a matching}\\|M|=k}}
\prod_{\{i,j\}\in M,\ i<j}R_{ij}[w_i,w_j]
\prod_{i\text{ unmatched in }M}\mu_i[w_i].             \tag{3}
$$

This is an algebraic definition over $\mathbb C$; no complex probability
law is assumed. For real Gaussian variables it is the usual matching
expansion of their cross moment. Earlier response notes index the same
layers by their mean degree $n-2k$, rather than their edge count $k$.
Under (1), the measured scalar is

$$
T_w(t)=\sum_{k=0}^{m}t^{n-2k}E_k(w),\qquad m=\lfloor n/2\rfloor. \tag{4}
$$

The **support** of a word is the set of positions with color 1 or 2.
A zero position means measurement of the reference coordinate $e_0^*$;
it does not mean that the site is omitted. Write $0$ for the all-zero
word, $i:a$ for the word with color $a$ at site $i$, and similarly for
two or three specified positions.

**Definition 1 (the probe set).** Include all words of support at most
two. For every distinguished site $k$ and color $a\in\{1,2\}$, list the
other sites in increasing order as $v_0,v_1,\ldots,v_{n-2}$. Choose pairs

$$
\{v_0,v_1\},\ \{v_0,v_2\},\ \{v_1,v_2\},\quad
\{v_0,v_j\}\ (3\leq j\leq n-2).                       \tag{5}
$$

For each pair $\{i,j\}$ in (5), include the word with color $a$ at $k$
and color $3-a$ at both $i,j$.

There are $1+2n+4\binom n2=2n^2+1$ words of support at most two.
The additional words number $2n(n-1)$: the uniquely occurring color
identifies the distinguished site, so there are no duplicates. This
proves (2). Deleting any nonzero position from a selected word leaves
another selected word. This closure will allow a change of local
coordinates without additional physical measurements.

**Lemma 2 (recovering labelled layers).** Choose $m+1$ nonzero amplitudes
with distinct squares. For each selected word, the scalar data (4)
determine all its $E_k(w)$ by an invertible linear system.

**Proof.** The interpolation matrix has entries $V_{s,k}=t_s^{n-2k}$.
Reversing its columns, and dividing row $s$ by $t_s^{n-2m}$, gives the
Vandermonde matrix in the distinct numbers $t_s^2$. It is invertible. QED.

The reconstruction below uses only $E_0,E_1,E_2$. Higher layers are
needed in the interpolation model because their contributions to the
measured values are generally nonzero.

## 3. A mean coordinate chart determined by the data

**Lemma 3 (mean normalization).** Suppose $\tau=E_0(0)\ne0$.
Then every compatible source has nonzero reference mean coordinates
$\alpha_i=\mu_i[0]$, and the data determine

$$
h_i^a=\frac{E_0(i:a)}{\tau},\qquad
x_i=(1,h_i^1,h_i^2),\qquad \mu_i=\alpha_i x_i,\qquad
\prod_i\alpha_i=\tau.                                 \tag{6}
$$

Let $K_i$ be the matrix with columns $x_i,e_1,e_2$, and define normalized
edge blocks

$$
C_{ij}=\frac{K_i^{-1}R_{ij}K_j^{-T}}{\alpha_i\alpha_j}. \tag{7}
$$

The normalized tensor obtained by applying $K_i^{-1}$ at all sites and
dividing by $\tau$ is $F(t e_0,C)$. Its layer coordinates, denoted $q_k(w)$,
are known at every selected word:

$$
q_k(w)=\frac1\tau
\sum_{S\subseteq\mathrm{supp}(w)}
\left(\prod_{i\in\mathrm{supp}(w)\setminus S}-h_i^{w_i}\right)
E_k(w_S),                                               \tag{8}
$$

where $w_S$ retains the nonzero positions in $S$ and sets the others to zero.

**Proof.** The layer $E_0$ is the product of the means, proving (6).
The matrix $K_i^{-1}$ subtracts $h_i^a$ times the reference coordinate
from outside coordinate $a$. Expanding its tensor product gives (8).
All subwords in that expansion were measured. Dividing the mean at
site $i$ by $\alpha_i$, and an edge by the two corresponding factors,
divides every full-site matching by $\prod_i\alpha_i=\tau$, proving
the normalization assertion. QED.

Here an **outside coordinate** means coordinate 1 or 2 in the normalized
basis, complementary to the mean direction $e_0$. It does not refer to
an unobserved site. Split the entries of $C$ into three types:

$$
A_{ij}^{ab}=C_{ij}[a,b],\quad
B_{ij}^a=C_{ij}[a,0],\quad
c_{ij}=C_{ij}[0,0],\qquad a,b\in\{1,2\}.                \tag{9}
$$

The symbol $B_{ij}^a$ is oriented: its outside endpoint is $i$.
Thus $B_{ji}^b=C_{ij}[0,b]$, while $c_{ji}=c_{ij}$.
The one-edge layer gives

$$
A_{ij}^{ab}=q_1(i:a,j:b),\quad
b_i^a:=\sum_{j\ne i}B_{ij}^a=q_1(i:a),\quad
c_*:=\sum_{i<j}c_{ij}=q_1(0).                           \tag{10}
$$

## 4. Separating the oriented mixed entries

**Lemma 4 (a fixed square mixed-edge system).** There is a square matrix
$M(A)$ of order $2n(n-1)$, determined by the known blocks $A$, such that
the selected three-outside entries of $q_2$, together with (10), give a
linear system for all the $B_{ij}^a$. Its determinant is not identically
zero for any $n\geq4$.

**Proof.** For three distinct outside sites $i,j,k$, with their indicated
colors, a two-edge matching must use one edge between two outside
sites and one edge from the remaining outside site to a reference site.
Consequently

$$
\begin{aligned}
q_2(i:a,j:b,k:c)
={}&A_{ij}^{ab}(b_k^c-B_{ki}^c-B_{kj}^c)\\
&+A_{ik}^{ac}(b_j^b-B_{ji}^b-B_{jk}^b)\\
&+A_{jk}^{bc}(b_i^a-B_{ij}^a-B_{ik}^a).
\end{aligned}                                         \tag{11}
$$

For each selected triple, move $q_2$ to the side containing the known
sum of $A b$. The remaining side is a linear form in the oriented
entries $B$; these are the rows of $M(A)$.

At the simultaneous witness

$$
A_{ij}=I_2\quad\hbox{for every }i<j,                   \tag{12}
$$

a selected triple with singleton color $a$ at $k$ isolates
$B_{ki}^a+B_{kj}^a$. For each fixed $(k,a)$, the selected pairs (5) form
one $(n-1)$-square block. Its first three rows and columns are

$$
\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix},
$$

and each additional row has ones in column 0 and its own new column.
The block determinant is $-2$. Ordering rows by $(k,a)$ and then (5),
and columns by $(k,a,j)$ with increasing partner $j$, gives

$$
\det M(I_2)=(-2)^{2n}=2^{2n}.                          \tag{13}
$$

Thus the system is invertible on a nonempty Zariski open set: the
complement of the polynomial determinant's zero set. QED.

This is a selected-row version of the three-outside argument in
[Lemma 4 of the one-direction response note](one-direction-source-reconstruction-2026-09-27.md).
The underlying cancellation identity was already established there.
The present use specifies a fixed quadratic-sized measurement list and
solves for all mixed entries directly, including their known row sums.

## 5. Recovering the pure reference entries

**Lemma 5 (complement sums give an explicit inverse).** Suppose the
mixed entries have been recovered and every block $A_{ij}$ has a nonzero
entry. For each pair choose such an entry $A_{ij}^{ab}$ and set

$$
H_{ij}^{ab}=(b_i^a-B_{ij}^a)(b_j^b-B_{ji}^b)
-\sum_{k\notin\{i,j\}}B_{ik}^aB_{jk}^b,
$$

$$
g_{ij}=\frac{q_2(i:a,j:b)-H_{ij}^{ab}}{A_{ij}^{ab}},
\qquad G_i=\sum_{j\ne i}g_{ij}.                        \tag{14}
$$

Then, for $n\geq4$,

$$
c_{ij}=g_{ij}+c_*-\frac{G_i+G_j}{n-3}.                \tag{15}
$$

**Proof.** A two-edge matching contributing to an entry with exactly
two outside sites has either their common $A$ edge and a disjoint pure
reference edge, or two mixed edges to distinct reference partners.
The latter contribution is $H$. Hence

$$
g_{ij}=\sum_{\{k,l\}\cap\{i,j\}=\varnothing}c_{kl}.
$$

Let $s_i=\sum_{j\ne i}c_{ij}$. Inclusion and exclusion give
$g_{ij}=c_*-s_i-s_j+c_{ij}$. Summing over $j\ne i$ gives
$G_i=(n-3)(c_*-s_i)$, since $\sum_i s_i=2c_*$. Solving these two
identities proves (15). QED.

The complement-sum matrix is the adjacency matrix of the Kneser graph
$KG(n,2)$, whose vertices are pairs and whose adjacent pairs are disjoint.
This is a classical matrix; see
[Brouwer–Haemers, *Spectra of Graphs*, Section 12.4.2](https://homepages.cwi.nl/~aeb/math/ipm/ipm.pdf).
The elementary inversion above also makes its use independent of any
spectral formula. The same complement-sum mechanism appeared in Lemma 5
of the earlier one-direction note. No new Kneser-matrix theorem is claimed.

## 6. Global reconstruction and arithmetic cost

**Theorem 6 (controlled-amplitude global source recovery).** For every
$n\geq4$, the fixed probes in Definition 1 at $\lfloor n/2\rfloor+1$
nonzero amplitudes with distinct squares recover a generic complex source
up to the unavoidable product-one site scalings

$$
\mu_i\mapsto\lambda_i\mu_i,\qquad
R_{ij}\mapsto\lambda_i\lambda_jR_{ij},\qquad
\prod_i\lambda_i=1.                                   \tag{16}
$$

More precisely, any compatible source is unique modulo (16) whenever
the following observable conditions hold:

1. The reference product $\tau$ is nonzero.
2. The matrix $M(A)$ is invertible.
3. Every $A_{ij}$ has a nonzero entry.

These conditions hold simultaneously on a nonempty Zariski open set.
The inverse is rational on each choice of nonzero entries in condition 3.
It uses polynomially many arithmetic operations in $n$ and no nonlinear
root selection.

**Proof.** Lemma 2 determines the required labelled coefficients from
the raw scalar data. Every alternative source giving those data has the
same nonzero $\tau$, so Lemma 3 aligns its mean directions and normalizes
its means to $e_0$. Equations (10), Lemma 4, and Lemma 5 then recover,
successively, every normalized edge entry. Thus the normalized source
is the same for every alternative, including ones not initially assumed
generic or close to the original.

To return to original coordinates, choose the unique representative
whose first $n-1$ reference mean coordinates are one:

$$
\mu'_i=x_i\ (i<n-1),\qquad \mu'_{n-1}=\tau x_{n-1},
$$

$$
R'_{ij}=K_iC_{ij}K_j^T\ (j<n-1),\qquad
R'_{i,n-1}=\tau K_iC_{i,n-1}K_{n-1}^T.                 \tag{17}
$$

These are precisely the site scalings $\lambda_i=1/\alpha_i$ for $i<n-1$
and $\lambda_{n-1}=\prod_{i<n-1}\alpha_i$, whose product is one.
All divisions used are by the observed nonzero quantities in the
hypotheses. The witness $\mu_i=e_0$, $A_{ij}=I_2$, with arbitrary mixed
and pure entries, satisfies all three conditions, by (13).

The largest linear solve has order $2n(n-1)$. Gaussian elimination
therefore gives a coarse $O(n^6)$ field-operation bound. Interpolation
at the $O(n^2)$ words, the at most eight terms per local coordinate
change, and the remaining formulas are polynomial as well. This is an
arithmetic-operation statement, not a bit-complexity or numerical
conditioning bound. QED.

The theorem presupposes exact data belonging to the controlled matching
model. The implemented consistency checks are not a complete test for
membership of arbitrary scalar data in that model. For the saved examples,
the audit verifies model membership and all returned parameters exactly.

**Proposition 7 (a three-site obstruction).** At $n=3$, even the complete
controlled family need not determine the covariance after fixing all
means.

**Proof.** Only $E_0$ and $E_1$ occur. With means $e_0$, change
$B_{01}^1$ by $+1$ and $B_{02}^1$ by $-1$, leaving all other mixed entries
fixed. Independently change $c_{01}$ by $+2$ and $c_{12}$ by $-2$.
All row sums, the total pure sum, and every outside block in (10) remain
unchanged, so both layers remain unchanged. The nonzero changes cannot
be site scalings with these same nonzero means. QED.

This explains a boundary of the response method; it does not assert that
four is a necessary minimum at every smaller size. At two sites the
constant layer is the whole edge block and is directly identifiable.

## 7. Common covariance and the observed mean space

The global mean vector of setting $s$ is the concatenation
$v_s=(\mu_0^{(s)},\ldots,\mu_{n-1}^{(s)})\in\mathbb C^{3n}$.
The **observed mean space** is the linear span of these vectors. No claim
is made about additional latent directions that none of the settings excite.

**Corollary 8 (rational shared-space recovery at even and odd orders).**
Consider any finite family of controlled sweeps with common edge blocks
$R$, each satisfying Theorem 6. The common covariance and observed mean
space are determined up to one common product-one site scaling. A
representative of that space is recovered rationally from the separately
recovered sources, without taking roots. No local independence of the
mean vectors is required.

At odd orders the individual means are also determined in the common
gauge. At even orders, independent whole-vector sign choices can remain
between settings; they do not change the recovered space.

**Proof.** Let $(u_s,S_s)$ be the representative returned by (17) for
setting $s$, and fix $(u_0,S_0)$ as reference. All blocks are nonzero,
because their corresponding normalized $A$ blocks are nonzero. From
each block choose a nonzero coordinate of $S_0$ and read

$$
q_{s,ij}=\frac{(S_s)_{ij}[a,b]}{(S_0)_{ij}[a,b]}
=\frac1{\lambda_{s,i}\lambda_{s,j}},                   \tag{18}
$$

where $\lambda_s$ is the product-one site scaling aligning setting $s$
to the reference covariance. The shared-source hypothesis ensures that
all coordinates of each block have this same ratio.

Set $\rho_{s,0}=1$. For $i\ne0$ choose any $k$ distinct from $0,i$ and set

$$
\rho_{s,i}=\frac{q_{s,0k}}{q_{s,ik}}
=\frac{\lambda_{s,i}}{\lambda_{s,0}}.                  \tag{19}
$$

The concatenated vector with blocks $\rho_{s,i}u_{s,i}$ is a nonzero
scalar multiple of the correctly aligned mean vector. Its span over
all settings is therefore the required mean space. Formula (19) is
rational and valid at either parity.

For uniqueness, after aligning one alternative shared source with the
reference setting, any residual site scalings obey $z_i z_j=1$ on every
edge. On the complete graph with at least three vertices these imply
that all $z_i$ have the same value $+1$ or $-1$. Their product must be
one. At odd $n$ only $+1$ remains; at even $n$ either sign is possible
for each additional setting. These are exactly whole-column signs in
the mean matrix and preserve its column space. QED.

This argument complements the earlier
[shared alignment theorem](certified-shared-source-alignment-2026-09-27.md).
Here projective alignment suffices for the observed space, so the even-
order sign ambiguity need not be resolved. The statement concerns the
complete nonzero edge support guaranteed by the present conditions;
sparse support graphs require their own scaling analysis.

## 8. Exact computational certificates

The [generator](../computations/matching-tensor-recovery-2026-09-26/controlled_amplitude_recovery.py)
passes only the probe list, amplitude list, and measured scalar array to
the inverse. Planted parameters are used afterward to check the answer.
The [saved certificate](../computations/matching-tensor-recovery-2026-09-26/controlled-amplitude-recovery-certificate.json)
contains the scalar data, returned rational sources, exact nonzero
determinants, shared mean columns, and all rejected fixture seeds.

| Sites | Fixed probes | Amplitudes | Scalars per setting | Full sweep entries per setting | Shared mean rank |
| --- | --- | --- | --- | --- | --- |
| 4 | 57 | 3 | 171 | 243 | 4 |
| 5 | 91 | 3 | 273 | 729 | 4 |
| 6 | 133 | 4 | 532 | 2,916 | 4 |
| 7 | 183 | 4 | 732 | 8,748 | 4 |
| 9 | 307 | 5 | 1,535 | 98,415 | 4 |
| 11 | 463 | 6 | 2,778 | 1,062,882 | 4 |

Each row has four independently varying mean settings and one shared
covariance. All 24 sources are recovered exactly, up to the prescribed
gauge. The table compares compressed and full data for the **same
amplitude sweep**, not the cost of a different fixed-tensor experiment.

The separate [audit](../computations/matching-tensor-recovery-2026-09-26/verify_controlled_amplitude_recovery.py)
and [saved audit report](../computations/matching-tensor-recovery-2026-09-26/controlled-amplitude-recovery-audit.json)
check:

* Every stored raw datum with a separate scalar matching recurrence,
  and every datum again from the returned rational source.
* Every returned mean and edge entry against an independently derived
  product-one gauge of the planted source.
* The two-edge identities by direct enumeration of disjoint edge pairs,
  and the mixed matrix by a separately assembled coefficient rule.
* Equality of the recovered shared span to the planted common-gauge span,
  with exact rank four, including the even-order examples.
* The full determinant witness at orders 4 through 12, its basic
  pair-sum block through order 100, and the complement inverse through
  order 15. The all-orders justification is the proof above, not finite
  extrapolation from these checks.
* Independent mean sign changes at even orders, the explicit three-site
  ambiguity, invalid interpolation inputs, and a zero reference product.
* All 15 retained small-integer fixture failures, independently checking
  that the indicated mixed matrix is singular. These are rejected
  coordinate charts; the audit does not assert those sources are
  intrinsically unidentifiable by larger measurement sets.

Small-integer fixture draws produced several singular charts. The saved
generation schedule retains each failure and then uses a wider integer
range at nine and eleven sites. The accepted sources are examples, not
an estimate of a success probability. No noise is added in this study.
No full $3^n$ tensor is constructed in recovery or its examples; the
three-site boundary audit separately checks its 27 coordinate words.

Reproduce from the repository root:

~~~sh
.venv/bin/python computations/matching-tensor-recovery-2026-09-26/controlled_amplitude_recovery.py
.venv/bin/python computations/matching-tensor-recovery-2026-09-26/verify_controlled_amplitude_recovery.py
~~~

The Python environment needs NumPy and python-flint. The source-to-data
simulator and the independent scalar audit use subset recurrences; their
cost is exponential in the order. This does not alter the inverse's
polynomial field-operation bound once the scalar data have been supplied.

## 9. Attribution and remaining questions

The contribution developed here is the fixed probe construction, its
explicit all-orders rational inverse under mean-only amplitude control,
and its integration with recovery of the shared observed mean space.
The triple and complement identities are developments of the earlier
response arguments, not newly discovered Gaussian moment formulas.
Polynomial interpolation, rational changes of coordinates, pair-sum
linear algebra, and Kneser graphs are established tools.

[Pereira–Kileel–Kolda, *Tensor Moments of Gaussian Mixture Models: Theory
and Applications*](https://arxiv.org/abs/2202.06930) develops implicit
Gaussian moment computations and moment-based parameter estimation. Its
setting includes symmetric moment tensors and Gaussian mixtures. The
present result instead uses labelled sites and the controlled family (1).
This connection motivates comparison, but does not establish priority
for the specific inverse proved here.

[Gesmundo–Grosdos–Uschmajew, *Identifiability through special linear
measurements*](https://arxiv.org/abs/2505.24328) supplies general generic
identifiability from one more structured scalar measurement than the model
dimension. Its application to one fixed matching tensor remains the smaller
data-count result in the earlier note. The present construction uses more
scalar values and an extra source control, while supplying a particular
probe list and an explicit inverse. No optimality claim is made for (2).

Useful next questions are whether the selected matrix admits a more
local solve, whether data-dependent extra probes can rescue its singular
charts, and what stability bounds survive amplitude interpolation. The
largest unresolved target from the fixed-observation program remains
constructive global inversion from its compressed scalar data. The
controlled protocol does not answer it. Noise robustness, sample
complexity, real experimental realization of (1), larger local
dimensions, and nongeneric source classification also remain unproved here.
