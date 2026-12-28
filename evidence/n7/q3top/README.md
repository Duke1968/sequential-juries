# Excluding $3564120$ by exchanging the second and fourth voters or sorting the suffix

Write $M=a_7$, $t=M^2$, and normalize by $M$. Consider
$$
 (x,y,1,w,b,c,e),\qquad
 0<e<b<c\le1/2<x<w<y<1,\quad
 w\ge29/32,\quad 0<t\le3/8 .
$$
**This order is suboptimal whenever voter five is informative at a live history.**
Apply the [small-voter result](../v3bsmall/README.md) for $b\le1/16$.
A copier in an optimum gives a [six-voter representative](../six_positions/seven.md).
For larger $b$ it suffices to compare to $3465120$ by exchanging
$y,w$ and to $3564210$ by sorting the suffix.
All differences use $4(\rho-1/2)/M$.

## Through four

On an active ballot define
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=(h+v)/D(v,h),\quad
 P(v,h)=\frac{(h+v)D(v,h)}{4h}.
$$
For incoming magnitude $v\ge0$, sign $i=\pm1$ occurs with probability
$P(iv,h)$ and leaves magnitude $K(iv,h)$. Along the exchange put
$h=y-s$, $k=w+s$, $0\le s\le y-w$. After vote one the magnitude
is $q=x/2$ and after vote two it is at most $(q+h)/2\le3/4$.
After vote three it is at most $7/8<k$. Thus all four ballots are active.

For incoming squared magnitude $X$, the
[second moment after an active vote](../moment/README.md) is
$$
 H_h(X)=X+\frac{(h^2-X)(1-tX)}{D_h(X)},\qquad
 D_h(X)=4-tX\tau_h(X),\qquad \tau_h(X)=\frac{t(h^2-X)}{1-tX}.
$$
By substitution,
$$
 H_1(X)=\frac{1+3X-t I(X)}4,\qquad
 I(X)=X(1-X)\left(1-\frac{t(1-X)}{D_1(X)}\right).
$$
Put $Q=q^2$, $p_i(h)=P(iq,h)$ and $v_i(h)=K(iq,h)$.
The expected squared magnitude after three is
$$
 A_h=\frac{1+3H_h(Q)-t\sum_i p_i(h) I(v_i(h)^2)}4.
$$
Hence the score through four is $k+A_h/k$. Write $[f]=(f(y)-f(w))/(y-w)$.
The exchanged minus original score through four divided by $y-w$ is
$$
 1-\frac{A_y}{wy}-\frac{[A]}{y}.
$$
Evaluate $[A]$ by linearity, with the product rule
$[p_i J]=[p_i]J(w)+p_i(y)[J]$. Direct subtraction gives
$$
 [H_\bullet(Q)] =\frac{4(y+w)(1-tQ)}{D_y(Q)D_w(Q)},\quad
 [p_i]=\frac{iq[t(Q+yw)-2]}{4yw},\quad
 [v_i]=\frac{2(1-tQ)}{D(iq,y)D(iq,w)} .
$$
For $J(h)=I(v_i(h)^2)$ enclose $[J]$ by multiplying
$[v_i](v_i(y)+v_i(w))$ by the interval derivative of $I$ over
the hull of the two squares. The derivative of $\tau_1(X)$ is
$-t(1-t)/(1-tX)^2$. This calculation in `rate2` stays bounded even
as the two high abilities approach each other.


### Sharpening at $t=0$

For `sharp` isolate the constant term. With $D_h=D_h(Q)$, put
$
 J_h=Q(h^2-Q)\left(1-\frac{t(h^2-Q)}{D_h}\right),
 \qquad N_h=\sum_i p_i(h)I(v_i(h)^2).
$
The identity $H_h(Q)=Q+(h^2-Q-tJ_h)/4$ and subtraction give
$
 [J]=(y+w)Q\left(1-\frac{t(y^2-Q)}{D_y}
 -\frac{4t(w^2-Q)}{D_yD_w}\right).
$
Rearrange the same through-four divided difference as
$
 1-\frac{4+9Q+3(w^2+wy+y^2)}{16wy}
 +\frac{t}{16}\left[\frac{3J_y+4N_y}{wy}+\frac{3[J]+4[N]}{y}\right].
$
The $t$-independent part decreases in $Q$ and increases in $w,y$.
For instance its derivative in $w$ is
$(4+9Q+3y^2-3w^2)/(16w^2y)>0$.
Use its lower endpoint from $Q_U,w_L,y_L$, add the interval correction,
and take the better of the two lower bounds.

## Remaining gains

Use $i,j$ for signs at two and three relative to the previous favorite.
Write $p=p_i(h)$, $v=v_i(h)$, $z=P(jv,1)$ and $u=K(jv,1)$.
Let $E(u,k)$ be the expected gains at votes five through seven given
the current lead $1+j(1+i)$, averaging over vote four of ability $k$.
Use the [stopped recursion](../u3weak/README.md#remaining-gains-and-clipping)
starting *before* vote four, omitting its gain already counted above.
For each sign pair the derivative of its contribution along the exchange is
$$
 (\dot p\,z+p\dot z)E+pz(E_u\dot u+E_k),\qquad
 \dot p=\frac{iq[2-t(Q+h^2)]}{4h^2},\qquad
 \dot v=-\frac{2(1-tQ)}{D(iq,h)^2},
$$
$$
 \dot z=j\dot v\frac{2+t(1-3v^2)}4,\qquad
 \dot u=j\dot v\frac{1-ut(1-2jv)}{D(jv,1)} .
$$
Sum over both signs independently. `dtail` encloses this sum for
$h,k$ in the common hull of $w,y$. The score is continuous and piecewise
rational with one-sided derivative bounds across copying thresholds.
Integration on $0\le s\le y-w$ therefore encloses the residual score
difference divided by $y-w$ in the same interval. Accept an exchange
only if the total lower endpoint is strictly positive. For $n$ equal
pieces use $s=(y-w)\xi$ and evaluate
$h=(1-\xi)y+\xi w$, $k=(1-\xi)w+\xi y$ on each closed piece of
$0\le \xi\le1$ by monotone endpoints. Average the $n$ lower bounds
before adding the through-four term.


### Use below $w=29/32$

The exchange test also gives a lower bound when
$27/32\le w<29/32$ and $x<w<y$. If a fourth voter of ability $k$
copies, subtract $\mathbb E[(U-k)_+^2]/k$ from the through-four
formula, with $U$ the third magnitude. This is the
[copying correction](../v3third/acb.md#changes-of-prefix).
At the exchanged endpoint $h=w,k=y$ one has
$U\le1/2+3w/8<w<y$. Thus omitting the original correction gives
a lower bound on the change. Along the path all later gains vanish
whenever $U\ge k>c$. Include zero in the derivative interval when
crossing that threshold and intersect $U,k$ with the active side
to evaluate its other branch. These are the rules of `dtail`.
This argument justifies the test on the larger domain. It does not
assert that the test passes there.

## Sorting the last three

First orient the first vote positively by reflection. Write
$a=v_+(y)$, $m=v_-(y)$, and
$$
 u=K(a,1),\quad s=K(m,1),\quad d=K(-m,1),\quad l=K(-a,1).
$$
The history $+++\!-$ favors the trailer at magnitude $h=K(-u,w)$.
The three ties $+--+$, $+-+-$ and $++--$ respectively have magnitudes
$r=K(-s,w)$, $r_2=K(-d,w)$ and $r_3=K(l,w)$.
These satisfy $0<h<r\le r_2\le r_3$. If $b\le r$ then the fifth voter
copies at every tie. [Suffix sorting](../suffix/README.md) weakly
improves all histories in this case, strictly on any $3$–$1$ history
where $b$ is informative. Thus restrict to $r<b$ and use the lower
cut from [the previous domain](../v3b1/README.md).

To compare $3564210$ with $3564120$, use the
[conditional suffix bounds](../v3b0/suffix.md) directly on all live
histories or the following uniform estimates from
[the quadratic test](../q3mid/verify.cpp). Scale the conditional difference
by $4/(M(c-b))$. With $\beta=b/c$, $\theta=tc^2$, $f=1/512$ and
incoming magnitude $bz$ for $0\le z\le1$, the lower bounds on ties
and on the trailer history respectively are
$$
 T\ge(z^2-4)/16-f,\qquad
 F\ge(6-4z-2z^2)/16-\theta z/3-f .
$$
The two guide traversals check these inequalities on the full box
$1/8\le\beta\le1,\ 0\le\theta\le3/32,\ 0\le z\le1$, using
the conditional formulas at magnitude $\beta z$ in units of $c$.
At each step bisect one interval according to widths with weights
$2,4,1$ for $z,\beta,\theta$. Endpoints are shared.

Let $A,B,B_2,B_3$ be the above four history probabilities, obtained
by multiplying the corresponding transition probabilities. Put
$k=h/r$ and now set $z=r/b$. All other histories have nonnegative
contribution. After multiplication by 16 a lower bound is
$$
 A[6-16f-(4+16\theta/3)kz-2k^2z^2]
 +B(z^2-4-16f)
 -\sum_{j=2,3:\,r_j<b}B_j(4+16f-(r_j/b)^2).
$$
Use $A_L$ even if the first bracket is negative, since the actual
trailer gain is nonnegative. Use $k_U,\theta_U,B_U$, and bound the
last two penalties from above, dropping one only if the corresponding
tie certainly copies. For the resulting quadratic $C-Dz+Jz^2$ use a
tangent on the feasible interval for $z$ if $J_L\ge0$. Otherwise
$C_L-D_Uz+J_Lz^2$ decreases and its right endpoint suffices.
The test requires strict positivity.

## Certificate

Run `sh n7/q3top/run.sh` at the root. Append $30$ for the upper
band only, $29$ for the lower band only, then optionally $j=0,\dots,5$
for one closed slab $j\le16t\le j+1$. Both
[guide traversals](../q3mid/verify.cpp) run first.
Start with $x,y\in[1/2,1]$, $b,c\in[1/16,1/2]$ and $e\in[0,1/2]$.
Use the [existing contractions](../v3b1/verify.cpp) and split on
weighted width with weights $(4,4,5,6,5,3,2)$ in $(x,y,w,b,c,e,t)$.
Children share the rounded midpoint. From depth four try the quadratic
sorting bound, the exchange and the direct sorting bound. The exchange
uses one piece, also trying four pieces from depth 13 and sixteen
from depth 24. Arithmetic uses the inherited $2^{-26}$ grid with
outward rounding and signed overflow traps. Depth and visit limits
abort on exhaustion.

| Band in $w$ | Visits | Maximum depth |
|---|---:|---:|
| $[15/16,1]$ | 481,742 | 23 |
| $[29/32,15/16]$ | 1,822,156 | 31 |

The two auxiliary traversals used 673,523 and 2,036,887 visits.
[Exact joint-likelihood diagnostics](check.py) compare both
through-four bounds and the residual integral against 210 rational
profiles including copying thresholds and near-coincident abilities.
