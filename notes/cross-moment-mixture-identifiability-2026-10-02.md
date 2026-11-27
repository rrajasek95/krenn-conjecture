# Identifying mixtures from one Gaussian cross moment

October 2, 2026. **Candidate theorem with a written argument and exact
computational certificates. Independent mathematical audit and a literature
priority review are pending. This is not part of the Lean-verified proof.**

The broader application is to the geometry of latent mixtures. The response
calculus developed around the matching model lets us verify tangent and
second-derivative conditions for a Gaussian cross-moment variety. Combined
with a published identifiability theorem, those conditions yield uniqueness
of a generic decomposition into as many as nine component tensors at seven
three-dimensional sites.

This concerns one full tensor with 2187 entries, not one scalar measurement.
It allows different cross-site covariance blocks in every component.

## 1. Model and candidate theorem

Let each of seven sites have vector space V_i = C^3. A source consists of
means mu_i in V_i and arbitrary cross-site blocks R_ij in V_i tensor V_j.
Its tensor is

\[
G(\mu,R)=\sum_{M\text{ a matching on }[7]}
 \bigotimes_{\{i,j\}\in M}R_{ij}
 \otimes\bigotimes_{i\text{ unmatched}}\mu_i,
\]

with factors put in site order. This is the polynomial Gaussian cross
moment. No positivity assumption is needed. Let X be the affine Zariski
closure of these tensors in (C^3)^{tensor 7}.

**Candidate Theorem A.** For each 1 <= k <= 9, a generic tensor

\[
T=T_1+\cdots+T_k,\qquad T_s\in X,
\]

has a unique unordered k-component decomposition in X. The generic
components are actual source outputs, since the parameterized image
contains a dense open subset of X. The affine dimension of the k-th
secant is 204k for 1 <= k <= 10.

The certificate below establishes the finite rank facts used in the
proof. The inference to generic uniqueness uses Massarenti and Mella,
[*Bronowski's conjecture and the identifiability of projective varieties*,
Theorem 1.5](https://arxiv.org/html/2210.13524v3#S1).
We use the dimension inequality in that original theorem, rather than
the weaker inequality in its restatement as Theorem 3.6 of the invariant
secant paper cited below.

**Parameter consequence.** Combining Theorem A with the repository's
[single-source seven-site recovery theorem](single-cross-moment-all-orders-2026-09-27.md)
identifies each component's means and cross-site covariance blocks, modulo
the unavoidable source gauges. The component-tensor theorem itself does
not rely on that prior recovery theorem.

For weighted statistical components T_s = w_s G(mu^(s),R^(s)), the gauge is

\[
\mu_i^{(s)}\mapsto\lambda_i^{(s)}\mu_i^{(s)},\quad
R_{ij}^{(s)}\mapsto\lambda_i^{(s)}\lambda_j^{(s)}R_{ij}^{(s)},\quad
w_s\mapsto w_s/\prod_i\lambda_i^{(s)}.
\]

Thus the cross moment does not separately determine probability weights
and absolute source scales. After absorbing each weight into its source,
the residual gauge has product_i lambda_i = 1. Within-site covariance
blocks never appear and are also unobservable.

## 2. Why the source variety has dimension 204

There are 7*3 + binomial(7,2)*9 = 210 source parameters. Product-one site
scalings preserve the full tensor and form a six-dimensional group.
On the open set where the first coordinate of each mean is nonzero,
normalize that coordinate to one at sites 1 through 6. The compensating
scale at site 7 makes the product of site scales one. This supplies a
rational chart with 204 free parameters that covers a dense part of X.
In particular, dim X <= 204.

The Jacobian minor in the certificate is nonzero of order 204, proving
the reverse inequality. Therefore dim X = 204, without relying on a
numerical parameter count or on the earlier source inverse.

X is irreducible as the closure of a polynomial image of an affine space.
It is a cone: scaling all parameters incident to one site scales the
output. It spans the entire 2187-dimensional tensor space because R=0
produces every product tensor. Its projectivization consequently has
dimension 203 and is nondegenerate in P^2186.

## 3. Matching derivatives compute the tangent spaces

Write G_S for the same matching moment on a subset S of the sites.
Differentiation with respect to a mean entry inserts that coordinate at
one site and leaves G on the complement. Differentiation with respect to
an edge entry inserts two coordinates and leaves G on their complement:

\[
\partial_{\mu_i(a)}G=e_a^{(i)}\otimes G_{[7]\setminus\{i\}},
\qquad
\partial_{R_{ij}(a,b)}G=
e_a^{(i)}\otimes e_b^{(j)}\otimes G_{[7]\setminus\{i,j\}}.
\]

Second derivatives are zero if the two parameter supports overlap.
Otherwise they insert all the specified coordinates and leave the moment
on the complementary sites. These are direct polynomial identities, not
finite-difference approximations.

For sources x_1,...,x_r in the chart, concatenate their Jacobians:

\[
J_r=[DG(x_1)\ \cdots\ DG(x_r)].
\]

This is the derivative of the sum map. The saved integer sources give
rank J_r = 204r modulo 1009 for every 1 <= r <= 10. Every recorded rank
has an explicit nonzero square minor. Nonzero reduction modulo a prime
proves that the corresponding integer determinant, and hence polynomial
minor over C, is nonzero. Consequently the same lower bound holds on a
nonempty complex Zariski open set. The chart dimension gives the matching
upper bound.

Equivalently, Terracini's lemma shows that these secants have the expected
dimension. This establishes more than numerical local evidence: the
nonzero minors certify a generic algebraic statement at this site count.

## 4. The second derivative verifies the Gauss-map condition

At the first recorded source let J=DG and choose the saved chart
direction v. Let H_v be the matrix whose column for a coordinate direction
u is D^2G(v,u). The exact certificate gives

\[
\operatorname{rank}J=204,\qquad
\operatorname{rank}[J\ H_v]=407.
\]

The order-407 minor has determinant 533 modulo 1009. Therefore the map

\[
u\longmapsto D^2G(v,u)\pmod{\operatorname{im}J}
\]

has rank 203. This is one evaluation of the differential of the tangent
space map, also called the Gauss map. Its full differential has at least
this rank.

Since X is a cone, the radial direction does not change its tangent
space. On the projectivization there are precisely 203 tangent
dimensions. The differential of its Gauss map therefore has full rank
generically. In characteristic zero this proves that its generic fibers
are finite, the nondegeneracy condition needed below.

There is an explicit radial check available in the same chart. Let a
scale all means and edges incident to site 7 and let P select these chart
coordinates. Since each matching uses site 7 exactly once,

\[
Ja=G,\qquad H_v a=J(I-P)v.
\]

Thus the radial direction lies in the projected Hessian kernel, exactly
as the geometric argument requires.

## 5. Applying the uniqueness theorem

For k components, the original Massarenti--Mella theorem requires:

1. An irreducible, nondegenerate projective variety of dimension d.
2. A nondegenerate Gauss map.
3. Nondefectivity of the (k+1)-st secant.
4. The inequality (k+1)d+k <= N for ambient projective space P^N.

Here d=203 and N=2186. The fourth condition is precisely
(k+1)*204 <= 2187. All four conditions hold for k <= 9 by the preceding
arguments and the certificates through ten components. This proves the
candidate theorem, subject to audit of this application and its arithmetic.

For k=10 the required inequality would be 2244 <= 2187, which fails.
The calculation proves generic finite ambiguity at ten components;
it does not prove unique decomposition there.

## 6. An all-orders consequence with a weaker conclusion

For odd n >= 7 and local dimension d >= 3, the existing single-source
identifiability theorem gives the affine source-image dimension

\[
D=nd+\binom n2 d^2-(n-1),\qquad M=d^n.
\]

The image closure is an irreducible cone invariant under the product of
the local GL(d) groups, and the ambient tensor product is an irreducible
representation of that product group. Blomenhofer and Casarotti,
[*Nondefectivity of invariant secant varieties*, Theorem 1.1](https://arxiv.org/html/2312.12335v2#S1),
therefore imply nondefectivity whenever

\[
r\le\left\lfloor M/D-D\right\rfloor.
\]

This means generic finite ambiguity for the r component tensors. It does
not supply the Gauss-map condition or unique decomposition at all orders.
Unlike Theorem A, this dimension formula uses the repository's prior
all-orders source theorem and inherits its evidence status.

For d=3, the bound permits 1458 components at n=13 (D=729), and 13725
at n=15 (D=976). It is vacuous at n=7,9,11. This explains why explicit
small-order certificates are useful alongside the abstract result.

## 7. Reproduction, novelty, and the next problem

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  computations/cross-moment-mixtures-2026-10-02/verify_mixture_geometry.py \
  --sites 7 --components 10
```

The [saved certificate](../computations/cross-moment-mixtures-2026-10-02/seven-site-ten-component-certificate.json)
contains every integer source, the Hessian direction, all minor row and
column indices, and their nonzero residues. Every selected minor is checked
with python-flint and a separate NumPy modular-elimination implementation.
A Python-integer scalar recursion checks every derivative column at nine
selected output words per source. The general derivative identities are
justified analytically in Section 3; those finite samples audit indexing.

The established literature already studies Gaussian mixture identifiability
from symmetric moments, including
[Blomenhofer's degree-six theorem](https://arxiv.org/abs/2307.03850).
The observation here is a different multilinear projection: one coordinate
is selected at each of seven vector-valued sites, and lower moments and
repeated-site moments are absent. The exact scope must be compared with
prior work before claiming historical novelty.

The matching response calculus supplies the explicit derivatives. The
general bridge from tangent geometry to uniqueness belongs to the cited
authors. Neither theorem is attributed to the Krenn--Gu argument.

The next substantive goal is a constructive, stable mixture inverse that
uses these response identities. Generic uniqueness alone provides neither
an efficient decomposition algorithm nor a noise guarantee. A further
structural target is an analytic proof of Gauss-map nondegeneracy and
secant nondefectivity at arbitrary site counts, replacing individual rank
certificates with a uniform theorem.
