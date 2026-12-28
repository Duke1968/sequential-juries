# Local sharpness at the limiting profile

**Theorem.** Use the [notation and constant](README.md) of the limiting comparison. There is a neighborhood of
$$
 (z,b,c,x,y,1,C,t)=(j(t_*),1,1,1,1,1,C_*,t_*)
$$
in which the following hold for strictly ordered profiles.

1. Only $3456210$ and $3456120$ can maximize reliability. The larger reliability wins, with both optimal in case of equality.
2. At every $C\ge C_*$ the unique optimum is ADO.
3. Every $C<C_*$ sufficiently close to $C_*$ occurs with $3456120$ uniquely optimal.

This is a local assertion. Its finite comparisons, including the derivative checks at the algebraic point, are computer-assisted. [Verification](verify.py) uses 42 rational order classes and one enclosure of the limiting scalar. It does not test a finite grid of neighboring strict profiles to infer optimality.

## 1. The other permutations

At the limit only the positions of the strongest and weakest voters distinguish the 42 classes of orders. At the rational surrogate
$$
 p=.287061100418,\quad C=2.465197359983,\quad z=.973512219335,
 \qquad x=y=b=c=1,
$$
the class with the strongest fourth and weakest seventh strictly beats each other class by more than $5\cdot10^{-6}$ in physical reliability. The calculation uses [posterior increments](../core/README.md) rounded down at precision 100 bits with 35 units of slack. Every physical ability changes by less than $10^{-9}$ to reach the exact center by the root bracket. The [continuity bound](../regimes/neighborhoods.md) gives a Lipschitz constant below 45, and applies unchanged at repeated abilities by continuity. Thus these strict comparisons persist at and near the center.

Consider now the surviving class. Use five independent normalized slot variables $X,Y,D,a,h$ for positions $1,2,3,5,6$ around one, holding $p,C,z$ fixed. The scaling by $p$ stays fixed during these local exchanges. In the [opening formulas](README.md) use $(X,Y,D)$ in place of $(x,y,1)$, and write
$$
 f(v)=P(v,D)K(v,D)^2+P(-v,D)K(-v,D)^2,
 \qquad F=P(X/2,Y)f(U)+P(-X/2,Y)f(m).
$$
Up to an additive constant and positive factor, the objective is
$$
 F+4C[A G+B N]
$$
with $G,N$ the suffix gains on the 3–1 and 2–2 histories. Indeed observing $C$ gives expected advantage $C/4+F/(4C)$ in normalized units.

On the first history $G=H(a,h)-k$ plus a terminal gain with vanishing derivative at the center. On the second, the only threshold decisions are whether the first voter is informative and whether the second is informative after a confirmation or a copy. Let $i,j_0\in\{0,1\}$ indicate these events. With $\alpha=(1-t)/2$, the branch differential of $N$ at the center is the differential of
$$
 W=i(a-l),\qquad Z=j_0(h-l-\alpha W),\qquad
 \widehat N=\alpha\big[(1/4+g(1/2,z)/2)W+(z/4)Z\big].
$$
This follows from the first-order dissent probabilities $\alpha W,\alpha Z$. The immediate gains at either barely informative vote vanish to second order. After first-voter dissent the remaining gain tends to $1/4+g(1/2,z)/2$, and after second-voter dissent it tends to $z/4$.

Differentiating $F+4C[A(H-k)+B\widehat N]$ in each slot, all four patterns give the following strict enclosures at the center.

| Slot | 1 | 2 | 3 | 5 | 6 |
|---|---|---|---|---|---|
| Partial derivative | $(.280,.285)$ | $(.377,.387)$ | $(.498,.517)$ | $(.061,.129)$ | $(.043,.102)$ |

The branch extensions are smooth there, except for squared positive parts with continuous derivatives. Hence in a common neighborhood all branches strictly prefer positions $3,2,1$ in that order to either remaining position. Swapping an inverted pair of comparable slots on its fixed-sum segment strictly improves the objective by integration. Work in a small box invariant under permutations of the five slot variables. On a threshold interval differentiate along the copying branch, and elsewhere use the finite piecewise rational formulas. This proves the first assertion.

## 2. A smooth lower bound across the final copying threshold

It remains to compare ADO with $3456120$. Denote the two orders of the first suffix pair by $cb$ and $bc$ with $b<c$. If $l\ge b$, ADO dominates on the tie by the [suffix lemma](../suffix/README.md) and strictly improves on 3–1 since $k<b$. Suppose $l<b$.

On the tied path replace the actual gain in ADO by the smooth formula $T(c,b,z)$ from the limiting comparison. This gives a lower bound. Indeed the only possible clipping is when the second voter copies after a first confirmation. If the incoming magnitude $v$ is just above $b$, the continuation $J(v,b,z)$ is negative since $J(b,b,z)=0$ and $J_v(1,1,z)=-\alpha z/4<0$. The actual gain is zero. The rival uses $T(b,c,z)$ exactly.

Write $P_{ah}=P(k,a)P(K(k,a),h)$ and $j_{ah}=K(K(k,a),h)$. Define the divided differences
$$
 d_H=\frac{H(c,b)-H(b,c)}{c-b},\quad
 d_P=\frac{P_{cb}-P_{bc}}{c-b},\quad
 d_T(z)=\frac{T(c,b,z)-T(b,c,z)}{c-b}.
$$
All three extend smoothly. At the center, $d_H=d$, $d_T(z)=-e(z)$ and $.214<d_P<.216$ by differentiation. Since $H(a,h)=P_{ah} j_{ah}$ and $j_{bc}d_P>d_H$, necessarily $j_{cb}<j_{bc}$ near the center.

On the 3–1 path the terminal contribution to the divided difference is
$$
 W(z)=\frac{P_{cb}(z-j_{cb})_+^2-P_{bc}(z-j_{bc})_+^2}{4z(c-b)}.
$$
For $z\le j_{bc}$ this is nonnegative. Furthermore $d_T$ decreases in $z$ near the center since $e'(j)>0$. For $z\ge j_{bc}$ both squares may be used without clipping, and
$$
 W'(z)=\frac{d_P}{4}
 -\frac{H(c,b)^2/P_{cb}-H(b,c)^2/P_{bc}}{4z^2(c-b)}
 \longrightarrow \frac{d_P-d_H/j}{2}>.10
$$
at the center. Meanwhile $R e'(j)<.04$ by the explicit formula. Therefore $W(z)+R d_T(z)$ increases for $z\ge j_{bc}$ sufficiently near the center. In both cases the actual ADO advantage divided by $pA(c-b)$ is bounded below by
$$
 \Phi=d_H+R d_T(j_{bc}). \tag{1}
$$
At the center $\Phi=0$. This proves in particular why the terminal ability $j$ gives the adverse limiting margin locally.

## 3. Feasible directions

Take local coordinates
$$
 \xi=(C-C_*,\ 1-y,\ y-x,\ x-c,\ c-b,\ b-l).
$$
These determine all variables of (1) smoothly. Indeed $l=K(-s,C)$ with $s=K(K(-x/2,y),1)$ has $\partial_t l>0$ at fixed $C,x,y$ there. The implicit derivative of $t$ is $(\dot l-\dot l|_{t\ {\rm fixed}})/\partial_t l$.

At the center the six partial derivatives of $\Phi$ in these coordinates have the following enclosures.

| Coordinate | $C-C_*$ | $1-y$ | $y-x$ | $x-c$ | $c-b$ | $b-l$ |
|---|---|---|---|---|---|---|
| Derivative | $(.022,.023)$ | $(.044,.045)$ | $(.025,.026)$ | $(.053,.054)$ | $(.096,.097)$ | $(.147,.148)$ |

For reproducibility, the divided differences need no division by an interval containing zero. If $r=(b+c)/2$, then
$$
 \frac{f(c,b)-f(b,c)}{c-b}
 =\left.\partial_h f(r+h,r-h)\right|_{h=0}+O((c-b)^2).
$$
Use this for both $H$ and $T$ in (1), treating $j_{bc}$ as fixed with respect to $h$ but differentiating it in $\xi$. The [verifier](verify.py) uses nested forward derivatives on the rational bracket for $t_*$ and outward rounding to multiples of $2^{-60}$. The first derivative at equality is unaffected by the quadratic remainder.

For $C\ge C_*$ all coordinates are nonnegative and at least one is strictly positive. Thus $\Phi>0$ sufficiently near the center by differentiability and the strictly positive partials. This proves the second assertion. The strict witnesses from the [limiting construction](README.md) approach the center from below, so the first assertion makes their winning order unique. This gives the third assertion.
