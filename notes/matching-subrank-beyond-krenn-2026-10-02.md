# Matching tensors: exact subrank, tensor powers, and degeneration

**Status:** mathematical deductions and exact finite certificates, not a new
Lean formalization. The one-copy bound below is an immediate corollary of the
repository's proved Krenn–Gu theorem. The prism degeneration was already in
the repository. The 14-term restriction is an explicitly checked witness;
neither its optimality nor its novelty in the literature is asserted.

The proposed extension of the one-copy obstruction to tensor powers or
degeneration is false. A fixed six-site tensor satisfies

\[
 Q(T)=2,\qquad Q(T^{\boxtimes2})\ge14,\qquad
 \sqrt{14}\le\widetilde Q(T)\le5.
\]

Here powers retain the same six parties: each party can act jointly on its
copies. They are tensor Kronecker powers, not twelve independent parties.
The one-copy Krenn–Gu theorem does not apply to those joint operations.

## 1. Already proved: the ordinary-subrank corollary

Write

\[
 H(A)=\sum_{M\in\operatorname{PM}(n)}\bigotimes_{uv\in M} A_{uv},
 \qquad A_{uv}\in V_u\otimes V_v.
\]

For arbitrary local linear maps \(L_v:V_v\to W_v\), distributivity gives

\[
 (\bigotimes_vL_v)H(A)=H(A'),\qquad
 A'_{uv}=(L_u\otimes L_v)A_{uv}.
\]

Thus local restrictions preserve the matching-tensor model. Subrank \(Q(T)\)
is the largest \(s\) for which such maps produce
\(I_s=\sum_{a=1}^s e_a^{\otimes n}\). For even \(n\ge6\), an \(I_3\)
restriction contradicts Krenn–Gu, and any larger diagonal restricts to
\(I_3\). Therefore

\[
                         Q(H(A))\le2.
\]

This is independent of the original finite local dimensions. It is an
established corollary, not an additional open problem or a new proof of
Krenn–Gu. The historical caution about row-monomial maps in
[the incidence note](perfect-matching-incidence-subrank.md) does not block
this deduction: arbitrary maps simply replace every edge by another
arbitrary edge tensor.

## 2. A fixed tensor whose square contains a 14-term diagonal

Let \(T=T_{K_6}\) be the perfect-matching incidence tensor of the complete
graph on vertices \(0,\ldots,5\). At vertex \(v\), the five basis vectors
are indexed by its possible partners \(u\ne v\). For a matching \(M\),
write \(p_M(v)\) for the partner of \(v\). Then

\[
                  T=\sum_{M\in\operatorname{PM}(6)}
                         \bigotimes_{v=0}^5 e_{p_M(v)}.
\]

There are 15 terms, all with coefficient one. Its subrank is exactly two:
the upper bound is Section 1; for the lower bound retain at every site the
two incidence symbols belonging to a Hamiltonian six-cycle. That cycle has
exactly its two alternating perfect matchings, giving \(I_2\).

Enumerate the 15 matchings by their partner words in this order:

```text
 0: 1 0 3 2 5 4       5: 2 5 0 4 3 1      10: 4 3 5 1 0 2
 1: 1 0 4 5 2 3       6: 3 2 1 0 5 4      11: 4 5 3 2 0 1
 2: 1 0 5 4 3 2       7: 3 4 5 0 1 2      12: 5 2 1 4 3 0
 3: 2 3 0 1 5 4       8: 3 5 4 0 2 1      13: 5 3 4 1 2 0
 4: 2 4 0 5 1 3       9: 4 2 1 5 0 3      14: 5 4 3 2 1 0
```

The following 14 ordered pairs of matchings form an induced matching in
the six-partite support of \(T^{\boxtimes2}\):

```text
(2,14), (7,9), (12,5), (6,13), (10,7), (11,9), (5,10),
(13,12), (4,1), (1,8), (11,5), (1,3), (6,2), (14,7).
```

Number these pairs \(j=0,\ldots,13\). At vertex \(v\), map the coordinate
\((p_{M_j}(v),p_{N_j}(v))\) to \(e_j\), and map every other coordinate
to zero. The 14 selected coordinates are distinct at each vertex. Of all
225 source terms, exactly the selected 14 survive. Each maps to
\(e_j^{\otimes6}\) with coefficient one. The verifier checks both the
induced-support condition and every coefficient of the resulting tensor.
Consequently

\[
                    Q(T^{\boxtimes2})\ge14>4=Q(T)^2.
\]

Since restrictions tensor together, \(Q(T^{\boxtimes2m})\ge14^m\).
The asymptotic subrank
\(\widetilde Q(T)=\lim_k Q(T^{\boxtimes k})^{1/k}\) therefore satisfies
\(\widetilde Q(T)\ge\sqrt{14}\approx3.741657\). Local dimension gives
the upper bound 5. These bounds do not determine the exact value, and the
witness is not claimed to maximize even monomial subrank of the square.

## 3. Slice rank and the invariant-theory comparison

For even \(n\ge6\), the normalized incidence tensor \(T_{K_n}\) has
every one-site reduced matrix equal to \(I_{n-1}/(n-1)\). Indeed, each
partner occurs in \((n-3)!!\) of the \((n-1)!!\) matchings, and distinct
matching words never agree at all but one vertex, so off-diagonal reduced
matrix entries vanish.

Here is a direct proof that such a tensor of equal local dimension \(d\)
has slice rank \(d\). If its slice rank were \(r<d\), there would be
subspaces \(U_v\subset V_v\) with \(\sum_v\dim U_v\le r\) such that
the tensor lies in the sum of the spaces having \(U_v\) in factor \(v\).
Let \(P_v\) be the orthogonal projector onto \(U_v\), acting in that
factor. These projectors commute, their common complementary projector
annihilates the tensor, and

\[
 I-\prod_v(I-P_v)\ \le\ \sum_vP_v.
\]

Taking expectation in the normalized tensor gives
\(1\le\sum_v\operatorname{tr}(P_v)/d\le r/d\), a contradiction.
The reverse inequality is the usual expansion in any one factor.
Tensor powers have the same uniform-marginal property. Thus

\[
 \operatorname{SR}(T_{K_n}^{\boxtimes k})=(n-1)^k,
 \qquad Q(T_{K_n})=2.
\]

This is a precise comparison with Tao's slice-rank method: its upper bound
on subrank is strictly weaker here. Uniform marginals also mean the tensor
is a zero of the moment map for the product of special linear groups, the
standard setting of tensor scaling and geometric invariant theory. Small
exact subrank here is not explained by instability.

Neither the existence of large slice-rank/subrank gaps nor uniform-marginal
examples is new in general. These statements identify the behavior of this
specific matching family; they do not improve cap-set bounds or settle a
problem posed by Tao or Mumford.

## 4. The existing prism already defeats a border-subrank bound of two

In local dimension three, put colors \(a,b,c\) on the prism edges:

| Color | Edges |
|---|---|
| a | 01, 34, 25 |
| b | 12, 45, 03 |
| c | 02, 35, 14 |

Its four perfect matchings give the fixed tensor

\[
                     P=a^6+b^6+c^6+bcabca.
\]

The three pure terms can be distinguished by local symbols. Projection
onto \(a,b\) kills the extra word and proves \(Q(P)\ge2\), while
Krenn–Gu gives \(Q(P)=2\).

Apply diagonal local maps with powers of \(t\), in color order \(a,b,c\):

```text
site 0: (-1, 0,-1)
site 1: ( 0, 0, 1)
site 2: ( 1, 0, 0)
sites 3,4,5: (0,0,0).
```

For nonzero \(t\) these maps send \(P\) exactly to
\(I_3+t^2bcabca\). Hence the border subrank of this *fixed tensor* is
three, maximal for its local dimension. This degeneration is a local-map
version of the prism already recorded in [the tensor route](tensor-route.md)
and [the complex rate note](complex-rate-bound-2026-09-26.md).

Its asymptotic subrank is also exactly three, with an elementary proof.
In \(P^{\boxtimes k}\), retain at every site the ternary words of one
common type \((k_a,k_b,k_c)\). Suppose a source term uses the extra word
in \(m\) copies. Those positions contribute \(m\) additional b's at
site 0 and \(m\) additional c's at site 1; the pure positions have the
same color counts at both sites. Equal types therefore force \(m=0\).
The surviving tensor is diagonal of size

\[
                      \binom{k}{k_a,k_b,k_c}.
\]

Balanced types have exponential growth rate three. In particular
\(Q(P^{\boxtimes6})\ge90>64\), and
\(Q(P)=2<\underline Q(P)=\widetilde Q(P)=3\).

## 5. There is no universal two-copy bound depending only on one-copy subrank

This stronger counterexample is elementary and **does not require the
new Krenn–Gu proof**. It is useful as a limitation, not as a claimed major
application of that proof.

For \(n=2m\ge6\), let \(M_0,M_1\) be the alternating perfect matchings
of a Hamiltonian cycle. At every vertex use basis \(e_{c,a}\), with
\(c\in\{0,1\}\) and \(1\le a\le r\). Put on each edge of \(M_c\)
the tensor \(\sum_a e_{c,a}\otimes e_{c,a}\). The matching output is

\[
 C_{m,r}=\sum_{c=0}^1
             \bigotimes_{uv\in M_c}
                    \left(\sum_{a=1}^r e_{c,a}^{(u)}e_{c,a}^{(v)}\right).
\]

Each summand is a tensor product across a nontrivial partition, so
partition rank is at most two and \(Q(C_{m,r})\le2\). Keeping only
index \(a=1\) gives \(I_2\), so equality holds. This uses the diagonal
partition-rank lemma, also proved in [the tensor route](tensor-route.md).

On two copies, use at every vertex the explicit map

\[
 e_{c,a}\otimes e_{d,b}\longmapsto
 \begin{cases}e_{c,a},&d=1-c\text{ and }a=b,\\0,&\text{otherwise.}\end{cases}
\]

Only the two opposite-branch terms survive. The equality tests propagate
along \(M_0\cup M_1\), a connected cycle, so all edge indices must agree.
The output is exactly \(I_{2r}\). Therefore

\[
 Q(C_{m,r})=2,\qquad Q(C_{m,r}^{\boxtimes2})\ge2r,
 \qquad\widetilde Q(C_{m,r})\ge\sqrt{2r}.
\]

The gap is unbounded as local dimension grows, already at six fixed sites.
The finite verifier checks \(r=1,2,3,4\); the connected-cycle argument
proves the assertion for every positive integer \(r\).

## 6. What this establishes about the broader research direction

There are genuine mathematical connections, with distinct scopes:

- **Strassen's tensor complexity:** exact, border, and asymptotic subrank
  are different resources. Our explicit restrictions show that Krenn's
  obstruction concerns the first and does not automatically control the
  other two.
- **Tao's slice-rank method:** the complete-graph incidence tensors have
  fully computed slice ranks, whereas Krenn gives their much smaller
  exact subrank. This supplies a structured comparison, not a new cap-set
  theorem.
- **Mumford's invariant theory:** the prism is an explicit orbit
  degeneration, and complete-graph tensors have zero moment map. A proof
  relying only on instability or closed output equations cannot reproduce
  the exact Krenn obstruction in this setting.

The most concrete unresolved question from this investigation is the value
of \(\widetilde Q(T_{K_6})\), currently bracketed here by
\(\sqrt{14}\) and 5. This is a question left unresolved by this note;
we have not established that it is new to the literature. A larger claim
would require a general theorem about a wider family, or a demonstrated
improvement on an existing complexity or invariant-theory result.

The relevant primary literature is:

1. [Tao, *A symmetric formulation of the Croot–Lev–Pach–Ellenberg–Gijswijt
   capset bound* (2016)](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/).
2. [Derksen, Makam, Zuiddam, *Subrank and Optimal Reduction of Scalar
   Multiplications to Generic Tensors*](https://arxiv.org/abs/2205.15168):
   generic subrank and established separations from other tensor invariants.
3. [Biaggi, Chang, Draisma, Rupniewski, *Border subrank via a generalised
   Hilbert–Mumford criterion*](https://arxiv.org/abs/2402.10674),
   Advances in Mathematics 461 (2025): a direct modern connection between
   border subrank, invariant theory, and tensor complexity.
4. [Christandl, Vrana, Zuiddam, *Asymptotic tensor rank of graph tensors:
   beyond matrix multiplication*](https://arxiv.org/abs/1609.07476).
   Their graph tensors are products of pair tensors over graph edges,
   rather than sums over perfect matchings. Their theorems cannot be
   transferred merely because both constructions use graphs.

## 7. Exact replay

From the repository root:

```sh
python3 computations/matching-subrank-2026-10-02/verify.py
```

This checks the full 225-term square restriction, prism edge expansion and
local degeneration exponents, two exact type restrictions, four instances
of cycle activation, and uniform marginals for \(K_6,K_8\). It does not
reprove Krenn–Gu, certify optimality, or replace the general proofs above.
