# One weak voter and two high voters after the strongest

**Theorem.** Fix any ordered first three voters and put the strongest
voter $M=a_7$ fourth. Let $a_0<b_0<c_0$ be the remaining abilities with
$2a_0\le M<2b_0$. Use units of $c_0$ and put
$$
 a=a_0/c_0,\quad b=b_0/c_0,\quad k=M/c_0,\quad
 t=c_0^2,\quad T=M^2=tk^2,\qquad
 A=a1b,\quad B=b1a,\quad E=1ba .
$$
If $a$ is informative on any live history in $A$, one of $B,E$
beats $A$ strictly. Otherwise $E$ is at least as good. Together with
[last-pair sorting](../suffix/README.md) and [the case $2b_0\le M$](../q4credit/README.md)
this leaves just $B,E$ whenever $2a_0\le M$.

## Proof

Keep the [history labels](../suffix_half/paths.md) and
[mixture](../q4credit/README.md) with the same coefficients.
For conditional correctness $V$ divided by $c_0$, write
$$
 U=(V(B)-V(A))/(b-a),\quad W=(V(E)-V(A))/(1-a),\quad
 S_l=U+\lambda_lW,\qquad
 \lambda_l=\left(\frac{5(1-a)}{4(a-l)}-1\right)_+ .
$$
Let $G(l)=(1-l)C(l)$, with $1000C$ equal to
$80,61,58,55,48,38,20,0$ from the left endpoints
$1/16,3/16,6/16,7/16,8/16,9/16,10/16,11/16$.

By [spacing and informative ties](../suffix_all/README.md), assume
$15(b-a)<8(1-a)$. On any 3–1 history favoring the leader both
$U,W$ are nonnegative. On the 3–1 trailer history $h$ and on a
tie of magnitude at least $a$, $W\ge0$ by [conditional sorting](../suffix/README.md).
At the $++--$ tie, $J\ge k/2\ge a$.
If $r$ is absent or $r\ge a$, all ties have this copying property
for $a$, so conditional sorting suffices, strictly if $a$ is
informative somewhere. Hence assume $h\le r<a$.

### Joint comparison on opening agreement

The change from the earlier [joint estimate](../q4credit/joint.md)
is that $b$ can learn at $J$. If $J$ exists with $J<1$, put
$$
 D_h(v)=2+tv(h-v),\quad K_h(v)=(h+v)/D_h(v),\quad
 P_h(v)=(h+v)D_h(v)/(4h),\quad g(h,v)=(h-v)_+^2/(4h),
 \quad Y=K_1(-J),\quad p=P_1(-J).
$$
For $Y<b$ we use
$$
 U(J)\ge -p\,\frac{g(b,Y)-g(a,Y)}{b-a},\qquad
 W(J)\ge\frac{p(b-Y)(aD-b+Y)_+^2}{16abD(1-a)},\quad D=D_b(-Y).
$$
These are [the copying lower bounds](../q4suffix/copy.md).
For clarity, the first follows by forcing $b$ to copy in $B$.
Indeed the continuation after its vote, apart from a constant,
is $F(v)=(1+v^2)/4+P_1(-v)g(a,K_1(-v))$ at magnitude $v$.
It is convex by the supporting-line calculation there and increasing
on $[a,1]$. The mean new magnitude is at least $J$, so Jensen
justifies the forced vote. The second bound counts the observation by
$a$ after dissent by both $1$ and $b$ in $E$. Other extra gains are
nonnegative. For $Y\ge b$ use $U(J),W(J)\ge0$.

Consequently the same quadratic loss bound applies to
$-\min(0,S_h(J))$ as in the earlier joint estimate. In bounding
$p/(1-h)$ use $(1-J)/(1-h)\le 1-u$ with
$u=(a-h)/(1-h)$, since $J\ge a$. The [joint verifier](joint.cpp)
retains the earlier mass-ratio and trailer secants and proves
$$
 p_h S_h(h)+p_J\min(0,S_h(J))>p_hG(h).
$$
Here $p_h,p_J$ denote history masses. Increasing the common coefficient
to $\lambda_r$ preserves this bound. If $J$ is absent or $J\ge1$ use
the ordinary trailer comparison below.

The joint check covers the entire $T\in[0,1]$ range. In the
[earlier coordinates](../q4credit/joint.md#verification)
$(s,q,k,T,u,v)$, with $H=h/k$ and $v=(b-h)/(1-h)$, change the
order constraints to $a\le k/2\le b$. Intersect using
$$
 \frac{u}{1/2-(1-u)H}\le k\le\frac{v}{1/2-(1-v)H},\qquad
 u\le\frac{k(1/2-H)}{1-h}\le v .
$$
Both outer fractions in the first inequality increase in the ratio
argument and in $H$. Upper and lower bounds with a potentially
vanishing denominator are skipped or evaluated as clipped ratios.
The code also enforces $J\le1$ and $a\ge(k/8)/(1-21T/32)$ by the
split history. No comparison $b\le J$ is used.

### Ordinary trailer and opening-disagreement ties

Use the [conditional secants](../q4suffix/bounds.md) with coefficient
$5/4$ in place of $6/5$ and the heights above. These require
$$
 S_h(h)>G(h),\qquad
 S_l(l)+G(l)>\max(G(l)/2,L(l))\quad(l=r,R,\ l<a),
$$
where $L(l)$ bounds the loss from a second, copying tie.
For **physical** $b_0\le1/2$, $tb^2\le1/4$ and the
[earlier trailer and tie replay](../q4credit/tie.cpp) applies
unchanged. Its interval domains use only this scale bound, spacing
and the history lower bounds. The earlier joint replay is not used.

For $b_0\ge1/2$ the [supplementary verifier](split.cpp) covers
$ta^2\le1/4\le tb^2$. In the [copy loss](../q4suffix/copy.md)
replace the coefficient $e$ by $(1-2tab)_+$. Indeed $tab=a_0b_0\le1/2$,
so at $0\le s<b$ in a bin starting at $s_j$,
$$
 aD_b(-s)-b+s=2a-b+s(1-ta(b+s))\ge2a-b+s_j(1-2tab)_+ .
$$
All other conditional calculations are unchanged. The division guard
requires subdivision if $t_U>7/16$ and $b_U>15/16$.

If $R<a$, interpolate from $U(R)>0$ to $S_R(R)$ using
$\lambda_r\le\lambda_R$. Then $S_r(R)>-G(R)/2$. If $R\ge a$,
use $S_r(R)\ge-L(r)$ by the copy loss. The order
$p_h\ge p_r\ge p_R$ and decreasing $G$ pay for both split ties,
omitting absent histories. The total of $S_r$ is strictly positive.
Its two coefficients compare fixed orders before any vote.

## Replay

Run `sh n7/q4credit/tie.sh` for the earlier scale range and
`sh n7/eight7middle/run.sh` for the new checks. An optional
slab index $0,\ldots,13$ on the latter selects one joint slab.
Both use outward intervals on the $2^{-24}$ grid, signed overflow
traps, shared bisection midpoints and fatal depth and visit limits.
For the ordinary checks use the same initial slabs and weights as the
[earlier tests](../q4suffix/bounds.md#reproduction), starting $t$ at
$1/4$ and propagating both physical scale inequalities. For the joint
check use the same fourteen $s$ slabs and weights $(6,2,4,2,5,5)$.

| New check | Visits | Accepted | Maximum depth |
|---|---:|---:|---:|
| Ordinary trailer | 604,722 | 295,070 | 29 |
| Informative split tie | 17,986,391 | 8,991,647 | 29 |
| Joint | 119,321,758 | 58,189,025 | 48 |

The [exact diagnostic](check.py) verifies 360 joint bounds by direct
likelihoods, including 77 cases $b=J$ and 109 with $b>J$.
It compares the three full scores by two independent recursions on
72 profiles. The same code checks why both rivals are useful. In
physical order $(x,y,z,M,a_0,b_0,c_0)$ the profile
$(20,343,76,1000,498,502,559)/10000$ has $E<A<B$. The profile
$(39,25,65,100,35,51,77)/101$ has $B<A<E$.
These are comparisons at fixed prefixes only.
