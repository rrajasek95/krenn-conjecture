# From matching tensors to explicit matrix-multiplication barriers

**Status:** research derivations with an exact finite verifier, not Lean
formalized or independently reviewed. The asymptotic conclusions use existing
theorems of Strassen and Christandl–Vrana–Zuiddam. No new general tensor
invariant, literature-first claim, or improvement of the matrix-multiplication
exponent is asserted.

## 1. Outcome

Grouping six matching-tensor sites into three pairs gives explicit
three-factor tensors to which the established irreversibility theory applies.
For the two families below we determine asymptotic subrank exactly:

\[
 \boxed{\widetilde Q(P_r)=3r^{4/3}},\qquad
 \boxed{\widetilde Q(K_r)=8r^2+3(2r^2)^{2/3}}.
\]

Their three matrix flattenings have ranks \(2r^2+1\) and \(12r^2+1\),
respectively. Hence each fixed \(P_r\), for \(r\ge2\), and each fixed
\(K_r\), for \(r\ge1\), is irreversible. In the precise intermediate-tensor
model of Christandl–Vrana–Zuiddam, these tensors cannot yield exponent two.

Two particularly concrete cases are:

| Tensor | Concise local dimension | Exact asymptotic subrank | Lower bound on the exponent obtainable through this fixed tensor |
|---|---:|---:|---:|
| \(P_2\) | 9 | \(3\cdot2^{4/3}\) | \(2.1724493894\ldots\) |
| \(K_2\) | 49 | 44 | \(2.0568843924\ldots\) |

These numbers are **method barriers**, not lower bounds on the true exponent
\(\omega\). The table does not claim stronger barriers for standard
Coppersmith–Winograd tensors or for arbitrary algorithms.

We also disprove the simplest attempt to turn the repository's exterior
response operator into an invariant under joint operations on multiple
copies: its rank changes from 4 to 9 under an invertible operation within
one party. Thus the positive result below uses classical support entropy,
not a new extension of the replica proof.

## 2. Definitions and the two external theorems used

All tensors and maps are over \(\mathbb C\). Powers retain three parties;
each party can act jointly on all its copies. Write \(R(T)\) for tensor
rank, \(Q(T)\) for subrank, and

\[
 \widetilde R(T)=\lim_kR(T^{\boxtimes k})^{1/k},\qquad
 \widetilde Q(T)=\lim_kQ(T^{\boxtimes k})^{1/k}.
\]

A tensor is tight in a specified basis if injective integer weights on
each local basis have total zero on every supported triple. Strassen's
tight three-tensor theorem gives

\[
 \log\widetilde Q(T)
   =\max_{p\text{ on supp}(T)}\min_{i=1,2,3} H(p_i).       \tag{1}
\]

Here \(p_i\) are marginal distributions, and we use natural logarithms.
Both monomial and unrestricted asymptotic subrank have this value.
See Theorem 1.37 of [Christandl–Vrana–Zuiddam, *Asymptotic tensor rank of
graph tensors: beyond matrix multiplication*](https://ir.cwi.nl/pub/28609/28609.pdf).
Equation (1) is specifically a three-factor theorem; it cannot simply be
applied to our original six-party incidence tensor.

Define irreversibility by

\[
                  i(T)=\frac{\log\widetilde R(T)}{\log\widetilde Q(T)}.
\]

Theorem 3.1 of [Christandl–Vrana–Zuiddam, *Barriers for Fast Matrix
Multiplication from Irreversibility*](https://theoryofcomputing.org/articles/v017a002/v017a002.pdf)
says that the exponent bound supplied by an asymptotic conversion chain
from scalar multiplications through a fixed intermediate tensor \(T\)
and then to matrix multiplication is at least \(2i(T)\).
Since a flattening of rank \(d\) gives \(\widetilde R(T)\ge d\),
computing \(\widetilde Q(T)<d\) supplies a strict barrier above two.

## 3. A useful normal form

Take local spaces with basis \(0,1,\ldots,2q\), and define

\[
 S_q=e_{000}
 +\sum_{j=1}^q
   \left(e_{0,j,j}+e_{j,0,q+j}+e_{q+j,q+j,0}\right).         \tag{2}
\]

The positive symbols belonging to the two pair interactions at a party
are distinct. In particular (2) is not being identified with a standard
Coppersmith–Winograd tensor, whose shared-coordinate pattern is different.
Each flattening has rank \(2q+1\): its rows are nonzero and have disjoint
column supports.

For tightness, choose positive integers \(u_j,v_j,w_j\), all distinct,
and give the three bases weights

\[
 \begin{array}{c|ccc}
 &0&j&q+j\\ \hline
 A&0&v_j&w_j\\
 B&0&u_j&-w_j\\
 C&0&-u_j&-v_j.
 \end{array}                                               \tag{3}
\]

They are injective at each party and sum to zero on the support.

**Proposition.** For every positive integer \(q\),

\[
                       \widetilde Q(S_q)=3q^{2/3}.          \tag{4}
\]

**Proof.** Give probability \(1/(3q)\) to each noncentral term and zero
to \(000\). Every marginal then has probability \(1/3\) at zero and
\(1/(3q)\) at its other \(2q\) symbols, so its entropy is
\(\log3+(2/3)\log q\). This proves the lower bound using (1).

For the matching upper bound, call these marginal distributions
\(\mu_A,\mu_B,\mu_C\). Every support triple satisfies

\[
 \mu_A(a)\mu_B(b)\mu_C(c)\ge\frac1{27q^2},                \tag{5}
\]

with equality on all noncentral terms. For any distribution \(p\) on the
support, nonnegativity of relative entropy gives

\[
 \min_i H(p_i)\le\frac13\sum_i H(p_i)
 \le\mathbb E_p\left[-\frac13\log
                (\mu_A(a)\mu_B(b)\mu_C(c))\right]
 \le\log(3q^{2/3}).                                      \tag{6}
\]

Apply (1). This proves equality, not just an entropy upper estimate. QED.

## 4. The matching sources and their grouping

For a graph \(G\) on six sites, give site \(v\) a basis indexed by
\((u,a)\), where \(u\) is a neighbor and \(1\le a\le r\). Put on edge
\(uv\) the tensor

\[
          E_{uv}=\sum_{a=1}^r e_{(v,a)}^{(u)}\otimes e_{(u,a)}^{(v)}.
\]

Its matching output is the incidence tensor with \(r\) parallel edge
occurrences. For both graphs below its **six-party** subrank is exactly
two: Krenn–Gu gives the upper bound, and a Hamiltonian-cycle restriction
with one retained index gives the lower bound.

Now group the sites into three pairs. Within a group \(\{u,v\}\), the
internal edge contributes the single vector
\(\sum_a e_{(v,a)}\otimes e_{(u,a)}\). Use this vector as one basis
symbol, denoted 0. All externally matched coordinates keep their own
basis symbols. This is an exact compression to the local support spaces:
project the internal vector onto its first summand, then re-embed 0 as
the full sum to recover the tensor. It is not merely a degeneration.

### The prism

Use edges

```text
01, 12, 02; 34, 45, 35; 03, 14, 25
```

and groups \(\{0,3\},\{1,4\},\{2,5\}\). The all-vertical matching
becomes \(000\). Each of the other three matchings has one internal
edge and two edges between the other groups, giving a pair tensor of
rank \(r^2\). Their local coordinate spaces are disjoint except for 0.
Consequently the grouped tensor is

\[
                         P_r\cong S_{r^2}.                \tag{7}
\]

Thus it has concise dimension \(2r^2+1\), and (4) gives
\(\widetilde Q(P_r)=3r^{4/3}\).

### The complete graph

Use \(K_6\) and groups \(\{0,1\},\{2,3\},\{4,5\}\).
Its 15 underlying perfect matchings separate into:

- One matching with three internal edges, contributing \(000\).
- Six matchings with one internal edge: two for each internal group,
  contributing pair tensors of combined rank \(2r^2\) in each direction.
- Eight matchings with no internal edges. Each becomes a triangle of
  pair tensors, exactly the \(r\times r\) matrix-multiplication tensor
  \(M_r=\sum_{a,b,c} e_{a,b}\otimes e_{a,c}\otimes e_{b,c}\).

Each of the eight triangle patterns has its own coordinate space at every
group: two external incidences at one group uniquely determine that
underlying triangle matching. Those spaces are also disjoint from the
one-internal-edge spaces. Therefore this is a genuine direct sum:

\[
                    K_r\cong M_r^{\oplus8}\oplus S_{2r^2}. \tag{8}
\]

Each flattening consequently has rank \(8r^2+4r^2+1=12r^2+1\).
The exact verifier checks reconstruction and all of these block counts.

## 5. Exact asymptotic subrank of the complete-graph family

Matrix multiplication is tight. Direct sums of tight tensors are tight:
scale each block's weights and add block-specific constants with total
zero, avoiding the finitely many local collisions. Thus (1) applies to (8).
Do not assume unrestricted asymptotic subrank is always additive on direct
sums; the following calculation proves the value for these blocks.

Set \(q=2r^2\), \(B=3q^{2/3}\), and \(A=8r^2+B\). At each party,
define a probability distribution \(\mu\) by:

| Coordinate | Probability of each coordinate | Number |
|---|---:|---:|
| In the eight matrix-multiplication blocks | \(1/A\) | \(8r^2\) |
| The zero symbol of \(S_q\) | \(q^{2/3}/A\) | 1 |
| A nonzero symbol of \(S_q\) | \(q^{-1/3}/A\) | \(2q\) |

These probabilities sum to one. Every support triple except \(000\)
has product \(A^{-3}\); the central triple has product \(q^2A^{-3}\).
The relative-entropy argument (6) therefore gives the upper bound
\(\log\widetilde Q(K_r)\le\log A\).

For equality, give each term in a matrix-multiplication block probability
\(1/(rA)\), each noncentral \(S_q\) term probability \(q^{-1/3}/A\),
and the central term probability zero. The resulting marginals are exactly
those in the table, and all three entropies equal \(\log A\). Equation
(1) proves

\[
                 \widetilde Q(K_r)=8r^2+3(2r^2)^{2/3}.     \tag{9}
\]

At \(r=2\), this is the integer 44. The optimizing distribution is
uniform on the 88 noncentral support terms. The verifier checks its
marginals and all inequalities using rational arithmetic.

## 6. The actual matrix-multiplication barriers

Combining (4), (7), (9), the flattening lower bounds, and the external
irreversibility theorem gives

\[
 \boxed{\text{barrier}(P_r)\ge
       \frac{2\log(2r^2+1)}{\log(3r^{4/3})}},              \tag{10}
\]

\[
 \boxed{\text{barrier}(K_r)\ge
       \frac{2\log(12r^2+1)}
            {\log(8r^2+3(2r^2)^{2/3})}}.                 \tag{11}
\]

Strictness follows without numerical estimates. For \(x>1\),

\[
                    2x^3+1-3x^2=(x-1)^2(2x+1)>0.
\]

Use \(x=(r^2)^{1/3}\) for (10), and \(x=(2r^2)^{1/3}\) for (11).
The prism bound tends to 3 as \(r\to\infty\); the complete-graph bound
tends to 2. In particular, no uniform positive gap above two for the whole
complete-graph family follows from (11). Nor does (10) exclude the prism
parameter \(r=1\), where its value is exactly two.

The barrier concerns the stated conversion chain through the *whole fixed
tensor*, with its construction cost charged. It does not forbid discarding
blocks first and directly constructing a different, cheaper intermediate,
nor does it forbid other matching-based constructions or other algorithms.

## 7. Why naively tensoring the exterior response matrix fails

The repository's exterior response map at one three-dimensional site uses
matrices \((L_c)_{a,b}=\epsilon_{abc}\). Tensoring two such maps suggests
the operator

\[
                   F(w)=\sum_{c,f} w_{cf} L_c\otimes L_f
\]

on a merged nine-dimensional local space.
For \(w=e_0\otimes e_0\), its rank is four. For
\(w'=\sum_{c=0}^2 e_c\otimes e_c\), its matrix is

\[
 F(w')_{(a,d),(b,e)}=\delta_{ad}\delta_{be}-\delta_{ae}\delta_{bd},
\]

or \(F(w')=|I\rangle\langle I|-\mathrm{Swap}\).
It has eigenvalue 2 on \(I\), -1 on symmetric trace-zero matrices,
and +1 on antisymmetric matrices. Its rank is nine.

But the invertible local map
\(g=I+E_{4,0}+E_{8,0}\), with lexicographic local coordinates, sends
\(w\) to \(w'\). Its inverse is \(I-E_{4,0}-E_{8,0}\).
Thus the proposed rank is not even invariant under invertible joint local
maps, and cannot serve as a restriction monotone in this form.

This does not invalidate the original exterior identities. They are natural
under separate changes of basis at the original sites. The larger group
acting jointly on copies is the missing condition. In particular, this
counterexample does not rule out all possible constructions from replica
identities, only the displayed tensor product of local exterior maps.

## 8. A further limitation of grouping and the remaining research target

Grouping alone cannot preserve a special universal restriction on matching
outputs: every three-factor tensor is a restriction of a grouped six-site
matching output. To see this, use one perfect matching whose three edges
connect the three groups in a triangle. Give the AB and AC edges rank
\(d\), and the BC edge rank one. Its grouped tensor is
\(\sum_{i,j}e_{ij}\otimes e_i\otimes e_j\). Mapping
\(e_{ij}\mapsto\sum_k T_{kij}e_k\) at A realizes any
\(T\in\mathbb C^d\otimes\mathbb C^d\otimes\mathbb C^d\).

For the specific families studied here, the asymptotic subrank problem is
now completely evaluated by an existing theorem. No sound upper-bound
invariant can improve (4) or (9), because they have matching lower bounds.
Further work must either:

1. improve the *asymptotic rank lower bound* beyond the concise local
   dimension for one of these tight tensors; that would disprove
   Strassen's asymptotic rank conjecture and is a much harder problem;
2. treat a different family for which asymptotic subrank is not already
   determined; or
3. retain restrictions on allowed local operations and explicitly account
   for them, accepting that this addresses a narrower algorithmic model.

The replica counterexample shows why simply multiplying the current
response-rank certificates does not accomplish the first two. The current
outcome is an explicit application of established asymptotic theory and a
precise failure test for one proposed new method, not a solution of either
major open problem.

## 9. Replay and audit scope

```sh
python3 computations/matching-matrix-barriers-2026-10-02/verify.py
```

The standard-library verifier checks both graph families at \(r=1,2,3,4\):
the complete matching expansions, compression and reconstruction, exact
matrix-multiplication block supports, full flattening ranks, and injective
integer tightness weights. It checks rational entropy certificates for all
four prism cases and \(K_2\), plus the 4-to-9 replica counterexample using
exact rational elimination. Decimal barrier values are displays only.
The all-parameter proofs and the two cited asymptotic theorems, rather than
finite testing, justify the universal conclusions.
