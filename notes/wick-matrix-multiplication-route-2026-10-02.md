# Returning to matrix multiplication: a direct Wick tensor target

**Objective:** obtain a result that actually changes the complexity of
matrix multiplication, using ideas from the matching proof if possible.
The GHZ fidelity and border-subrank investigation is a separate branch.

**Status:** explicit reductions with exact checks, not a new bound on
the matrix multiplication exponent. The trace-cubic connection is already
established in the literature cited below. No novelty is claimed for this
reduction. The missing result is a faster rank decomposition, or a new
asymptotic lower-bound method, for the resulting tensors.

## 1. What the earlier matrix-multiplication work established

The [earlier note](matching-matrix-multiplication-barriers-2026-10-02.md)
analyzed two grouped incidence families using known entropy and
irreversibility theorems. It supplied method barriers, not an algorithm.
For the complete-graph family the grouped tensor is

\[
 K_r\simeq M_r^{\oplus8}\oplus S_{2r^2}.
\]

Here the eight matrix-multiplication copies occupy disjoint local spaces.
Constructing that direct sum by separately constructing its summands does
not provide a new way to multiply matrices. Its fixed-parameter barrier
does not exclude all other projections of matching tensors.

The next test is to identify incidence coordinates for different partners
before grouping. This combines matching contributions in the same
coordinates and gives a different tensor, with local dimension
\(r(r+1)/2\) instead of \(12r^2+1\). Its construction cost must still
be proved; a compact source description is not a low-rank algorithm.

## 2. The Gaussian moment tensor

On six sites, put the edge block \(I_r\) on every vertex pair. Its matching
output has coefficient

\[
 H(i_1,\ldots,i_6)
  =\sum_{M\in\operatorname{PM}(6)}\prod_{uv\in M}\delta_{i_u,i_v}
  =\mathbb E[g_{i_1}\cdots g_{i_6}],
\]

where \(g\) is a standard real Gaussian vector. The equality is a
polynomial Wick identity, also valid over complex coefficient spaces.
There is only one coordinate insertion per site, so the usual zero
within-site covariance convention has no effect on this formula.

Group the sites as \(12\mid34\mid56\). Pair the groups with complex
symmetric matrices \(X,Y,Z\), obtaining the trilinear form

\[
 G_r(X,Y,Z)=\mathbb E[(g^T Xg)(g^T Yg)(g^T Zg)].
\]

Its exact expression is

\[
\begin{split}
 G_r(X,Y,Z)={}&\operatorname{tr}X\operatorname{tr}Y\operatorname{tr}Z\\
 &+2\bigl(\operatorname{tr}(XY)\operatorname{tr}Z
          +\operatorname{tr}(XZ)\operatorname{tr}Y
          +\operatorname{tr}(YZ)\operatorname{tr}X\bigr)\\
 &+8\operatorname{tr}(XYZ).                                  \tag{1}
\end{split}
\]

Of the fifteen pairings, one is internal to all three groups, six have
one internal group, and eight connect the groups in a triangle.
Symmetry of the matrices and cyclic invariance of trace identify the
triangle contractions. This proves (1).

The tensor is concise on \(\operatorname{Sym}_r^3\), of local dimension
\(D=r(r+1)/2\). Indeed,

\[
 G_r(X,Y,I)=(r+4)\bigl(\operatorname{tr}X\operatorname{tr}Y
                              +2\operatorname{tr}(XY)\bigr), \tag{2}
\]

which is a nondegenerate bilinear form on complex symmetric matrices.
Consequently every flattening has rank \(D\).

Its associated cubic polynomial is

\[
 p_r(X)=8\operatorname{tr}(X^3)
              +6\operatorname{tr}X\operatorname{tr}(X^2)
              +(\operatorname{tr}X)^3.                       \tag{3}
\]

This brings the Wick construction directly into the known trace-cubic
approach to matrix multiplication.

## 3. An exact matrix-multiplication restriction

For arbitrary \(s\times s\) matrices \(A,B,C\), define symmetric
\(3s\times3s\) matrices

\[
 X(A)=\begin{pmatrix}0&A&0\\A^T&0&0\\0&0&0\end{pmatrix},\quad
 Y(B)=\begin{pmatrix}0&0&0\\0&0&B\\0&B^T&0\end{pmatrix},\quad
 Z(C)=\begin{pmatrix}0&0&C^T\\0&0&0\\C&0&0\end{pmatrix}.
\]

Their individual traces and pairwise product traces vanish, while
\(\operatorname{tr}(X(A)Y(B)Z(C))=\operatorname{tr}(ABC)\).
Thus

\[
                G_{3s}(X(A),Y(B),Z(C))=8\operatorname{tr}(ABC).
                                                                  \tag{4}
\]

The maps are linear and the scalar eight is invertible. Therefore
\(M_s\preceq G_{3s}\), for ordinary restrictions and hence for rank,
border rank, and asymptotic rank. This is an explicit implication for
matrix multiplication, with all three parties retained.

Conversely \(\operatorname{tr}(XYZ)\) on symmetric matrices is a
restriction of \(M_r\). Each trace-product term in (1) has rank at most
\(D\), and the triple-trace term has rank one. Consequently

\[
 R(M_{\lfloor r/3\rfloor})\le R(G_r)
                  \le R(M_r)+3D+1,\qquad r\ge3.             \tag{5}
\]

The same inequalities hold for border rank. It follows that

\[
 \liminf_{r\to\infty}\log_r R(G_r)
 =\liminf_{r\to\infty}\log_r\underline R(G_r)=\omega.      \tag{6}
\]

In particular, a proof of \(\underline R(G_r)=O(r^{2+o(1)})\)
would prove \(\omega=2\). A uniform upper bound with exponent below
the current published upper bound would improve matrix multiplication.
This is a target, not a rank estimate established here.

The symmetric/Waring rank of (3) also has growth exponent \(\omega\):
ordinary tensor rank is at most Waring rank, while a product of three
linear forms can be written as a sum of four cubes. Apply that identity
to a tensor decomposition evaluated at \(X=Y=Z\). The same argument
works for border rank. This general symmetrization route is prior work,
not a consequence newly supplied by Krenn--Gu.

## 4. A tempting Gaussian construction has a cubic cost barrier

One might try to obtain a cheap decomposition by replacing the Gaussian
expectation with finitely many point evaluations:

\[
                   p_r(X)=\sum_{a=1}^N w_a(v_a^T Xv_a)^3.     \tag{7}
\]

Even allowing arbitrary complex nodes and weights, every exact identity
of this form requires

\[
                              N\ge\binom{r+2}{3}.             \tag{8}
\]

Indeed substitute \(X=xx^T\). The left side becomes
\(\mathbb E[(g^Tx)^6]=15(x^Tx)^3\), while each right-side term
is a sixth power \(w_a(v_a^Tx)^6\). The middle catalecticant of the
left side has rank \(\dim\operatorname{Sym}^3\mathbb C^r
=\binom{r+2}{3}\). In a monomial normalization it is the Gaussian
moment matrix \(\Gamma_{\alpha,\beta}=\mathbb E[g^{\alpha+\beta}]\),
where \(|\alpha|=|\beta|=3\). It is positive definite over the reals,
because \(\mathbb E[q(g)^2]>0\) for every nonzero real homogeneous
cubic \(q\), and hence has the same full rank over the complexes.
Every sixth-power summand has catalecticant rank at most one.

Matrix rank is upper bounded by \(N\) also in limits, so the bound
continues to hold for border decompositions of this restricted type.
Tensor powers do not repair this restricted construction: the corresponding
moment flattening has rank \(\binom{r+2}{3}^{\,k}\).

Thus direct Gaussian point evaluation cannot provide a subcubic algorithm
through this family. A successful decomposition must allow more general
linear forms \(\operatorname{tr}(L_aX)\), with \(L_a\) not constrained
to rank one, or a different construction. This restriction is on the
proposed method, not on general tensor rank or on \(\omega\).

## 5. Work that remains relevant to the objective

The useful next mathematical question is whether the replica identities
can construct or obstruct general decompositions of (3), especially after
Kronecker powers. The existing proof assumes highly special diagonal
response equations and does not already supply such a result. The old
tensor-product exterior operator also failed invariance under joint local
maps, as recorded in the barrier note.

The present work verifies a direct target and rules out the simplest
Gaussian sampling construction. It does not provide a decomposition
beating known matrix multiplication, a lower bound on \(\omega\), or
a resolution of Strassen's asymptotic rank conjecture.

## 6. Exact replay and prior work

```sh
python3 computations/wick-matrix-multiplication-2026-10-02/verify.py
```

The replay checks (1) on every triple of symmetric matrix basis elements
for \(r=1,\ldots,6\), verifies every coefficient of the embeddings
\(M_1,M_2,M_3\preceq G_3,G_6,G_9\), and computes the cubic-moment
Gram determinants exactly. The all-size statements follow from the
displayed proofs, not from those finite checks.

- Chiantini, Hauenstein, Ikenmeyer, Landsberg, Ottaviani,
  [*Polynomials and the exponent of matrix multiplication*](https://arxiv.org/abs/1706.05074),
  Bulletin of the London Mathematical Society 50 (2018), 369--389,
  establishes the trace-cubic and symmetric-rank framework. This is the
  relevant prior work for assessing novelty; the trace-cubic bridge is
  already known.
- Christandl, Vrana, Zuiddam,
  [*Barriers for Fast Matrix Multiplication from Irreversibility*](https://theoryofcomputing.org/articles/v017a002/),
  gives the framework used in the previous barrier calculations. Those
  fixed-tensor numerical barriers have not been proved for \(G_r\).
- Dupont et al.,
  [*Improving the matrix multiplication exponent with modern optimization
  and AlphaEvolve*](https://arxiv.org/abs/2608.16884), August 2026 preprint,
  reports \(\omega<2.371177\). This is a verified-source benchmark for
  any claimed upper-bound improvement, not a result of this investigation.
