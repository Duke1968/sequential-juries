# Summing the costs when the last voter has at least half the fourth ability

We prove (1) for $1\le B\le2$. In (4) we may replace $C_s$ by
$$
 D_s=.41+.21s-.49c
$$
by using $M\ge.59q$ in the same tangent plane (its constant before substituting for $M$ is $.16984375$). This removes the dependence on $v$.

For confirmation, $\alpha^2/\beta\le3$. Indeed $k\le.75/(1+t/8)$, so $tk(z+k)$ is at most its bound at $t=z=1$, giving $\beta\ge4/9$. Expand (2), bounding $(J-qB)_+$ by $(J-q)_+$. For dissent, $l=Bs/2\le1$, so (3) applies. Use the tangent $B^3\ge H=4.6875B-3.90625$ at $5/4$ in the term $l-l^3$. Define
$$
\begin{aligned}
 R&=1-3l+ts(3-2s)(1+l)/2,\\
 D&=\frac{1-s}4\left[\frac s2(B-Hs^2/4)+\frac{1-l}{16}R_+\right],
 \qquad E=\frac{(1-s)s}8(1-l)^2,\\
 S&=(1-tD_s)(qD+JE)+ks,\qquad k=.007(2-B)+.036(B-1),\\
 V&=\frac{(1-v)v}8\left[(1-tC_v)(qB+J)+J(1+t/8)^2Bv+\frac34(J-q)_+B^2v^2\right]\\
 &\hspace{12mm}-[k+.06(1-q)(2-B)]v,\\
 L&=g+.010(8c/3)B-.04925(1-q)(2-B).
\end{aligned}
$$
By (5), $X/z\ge8c/3$ and $s-v\ge(1-t/2)q$ for $v>0$, it suffices to show
$$
 S<L,\qquad S+V<L+k(1-t/2)q. \tag{6}
$$
The first treats $v=0$, when we simply discard the favorable subtraction $-ks$.

## Reduction to endpoints

Both differences, left minus right, are convex in $B$. Indeed $(1-l)R_+$ is the maximum of zero and the product of two affine functions of nonpositive slope. Take $B=1,2$.

As functions of $t$, the differences exceed their endpoint chords by at most $.0008$. To verify this choose either $R$ or zero in $R_+$ and take the maximum afterwards. The only possible negative quadratic contributions come from $-tD_s(qD+JE)$ and $-tC_v(qB+J)(1-v)v/8$. Their total negative coefficient in magnitude is at most
$$
 \frac{.57}{4}\left(\frac1{64}+\frac3{256}\right)+\frac{.41}{256},
$$
using $s(1-s),v(1-v)\le1/4$, $1-l^2\le1$ and $q\le1/2$. Multiply by $(3/8)^2$ for the chord error. The other nonlinear terms are convex. Thus take $t=1/4,1$ with this allowance.

At these endpoints replace $R_+$ by $R$ for $B=1$, since $R$ decreases in $s$ and is positive at $3/4$. For $B=2$ use the upper bound $(1-(1.5-.75t)s)^2$, since its excess over $R$ is $s^2[(1.5-.75t)^2-t/2+ts]\ge0$. Use this convention in $D$ henceforth. Finally replace $S,V$ by
$$
 S_* = S+.49tD(c-1/8)^2,\qquad
 V_* = V+.46tB(1-v)v(c-1/8)^2/8 .
$$
These are majorants since $D\ge0$. Both are convex in $c$ because the additions cancel the negative quadratic coefficients. Thus $c=0,11/32$ suffice. All chord reductions hold for fixed $s,v$ throughout the larger rectangle $[0,.75]\times[0,.42]$.

## Completing squares

The following table gives separate bounds for $10^4S_*$ and $10^4 V_*$. Each entry $(a,b,d,m)$ means a bound by $a+bu+du^2\le m$ on the side $bu\ge0$, and by $a$ on the other side. Center $u$ at $.42,.25$ in $s,v$ respectively for $B=1$, and at $.56,.40$ for $B=2$.

| $B$ | $t$ | $c$ | $10^4 S_*$ | $10^4 V_*$ |
|---|---|---|---|---|
| 1 | $1/4$ | 0 | $222,17,-564,223$ | $95,173,-828,105$ |
| 1 | $1/4$ | $11/32$ | $128,30,-285,129$ | $-24,-193,-372,1$ |
| 1 | 1 | 0 | $159,-17,-321,160$ | $81,80,-943,83$ |
| 1 | 1 | $11/32$ | $124,9,-243,125$ | $-1,-142,-535,9$ |
| 2 | $1/4$ | 0 | $429,-49,-579,431$ | $276,112,-1444,278$ |
| 2 | $1/4$ | $11/32$ | $289,170,-137,317$ | $117,101,-480,119$ |
| 2 | 1 | 0 | $333,61,-182,339$ | $226,-15,-1447,227$ |
| 2 | 1 | $11/32$ | $277,171,-56,308$ | $174,223,-524,179$ |

Here are explicit arithmetic details for checking the table. For a quadratic write $M(a,b,d)$ for its maximum on the centered interval, i.e. the larger endpoint value, also including $a-b^2/(4d)$ if $d<0$ and $-b/(2d)$ lies inside. For either displayed polynomial $f$ write $f_i=f^{(i)}(\text{center})/i!$, taking zero above its degree. Direct substitution gives
$$
 f_0\le a,\quad 0\le f_1/b\le1,\quad
 M(f_2,f_3,M(f_4,f_5,f_6))\le d,\qquad M(a,b,d)\le m .
$$
The third bound is used by factoring out $u^2$ twice. For example in the seventh row the first function, shifted by $.56$, has constant between $332$ and $333$, slope between $60$ and $61$, and coefficients starting at degree two bounded above by $-338.89,823.92,-58.18,-90.23$ respectively (for odd degrees use also the lower bounds $823.91,-90.24$). On $[-.56,.19]$ the last two give a negative linear function, so $-338.89+823.92(.19)<-182$. The second function in that row is exactly
$$
 225.84375-14.53125u-1509.9609375u^2-155.2734375u^3.
$$
The first $m$ lies more than $36$ below $10^4L$ in every row. The two $m$'s together lie at least $9$ below $10^4[L+k(1-t/2)q]$, with equality in this margin in row seven. Both margins exceed $8$, proving (6) including the chord error.
