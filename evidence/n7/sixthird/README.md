# Bringing a stronger fifth voter into third place

**Theorem.** In the [six-observation problem](../twofold/README.md) at $C=a_7/a_6\ge2$, normalize by $p=a_6$ and put $t=p^2$. If $\max(x,y)\le z<c$ and $0<d<c$, then $x,y,z,C,c,d$ strictly loses to $x,y,c,C,\max(z,d),\min(z,d)$. Thus an increasing opening of an optimal list in the set of 60 must end with rank 5.

Raise vote three from $z$ to $c$, decreasing the original fifth from $c$ to $z$ at the same speed. Sort the remaining pair in descending order at each point. Write $z,c,d$ for the current abilities in positions three, five and six, and $j\in\{c,d\}$ for the one moving down.

Use [normalized updates](../topfive/README.md) $D(v,h)=2+tv(h-v)$, $P(v,h)=(h+v)D(v,h)/(4h)$, $K(v,h)=(h+v)/D(v,h)$ for $|v|<h$. The magnitude $v$ after two votes satisfies $v\le3z/4$ after agreement, $v\le z/2$ after a split. This follows from $K(v,h)\le(h+v)/2$ and $K(-v,h)\le h/2$ for $0\le v<h\le1$, with copying if $v\ge h$. Vote three is always informative.

For $q=\pm v$ put $u=K(q,z)$, $P_3=P(q,z)$. Conditional on the first two votes the scaled correctness is
$$
 4C[(\rho-1/2)/p-C/4]=\sum P_3[u^2+G(u,c,d)] .
$$
Here $G$ is the gain beyond four votes. Confirmation by $C$ leaves magnitude at least one, so only dissent can contribute. Write
$$
 M=2-tu(C+u),\quad k=(C-u)/M,\quad W=(C-u)M.
$$
If $k\ge c$ then $G=0$. Otherwise put
$$
 E=2-tk(c+k),\quad F=2+tk(c-k),\quad
 L=(c-k)/E,\quad H=(c+k)/F,\quad Q=(c-k)E/(4c),\quad P=1-Q .
$$
For $R=H,L$ let $y_R=(d-R)_+/(2d)$ and $g_R=d y_R^2$. Set both to zero for a suppressed branch. Thus
$$
 G=W g,\qquad g=(c-k)^2/(4c)+P g_H+Q g_L .
$$

| Code | History | Sixth-vote branches retained | Maximum $u$ | $\lambda$ | $\epsilon$ | $\gamma$ |
|---|---|---|---:|---:|---:|---:|
| $1$ | agreement, then confirmation | $H$ | $7/8$ | .42 | .009 | $3/8$ |
| $-1$ | agreement, then dissent | $L$ | $1/2$ | .42 | .009 | $0$ |
| $0$ | split, either vote | $H,L$ | $3/4$ | .463 | .005 | $1/4$ |

After dissent by $C$ the first row leaves the trailer favored at 3–1, the second leaves the leader favored at 3–1, and the third leaves 2–2. Decimals are exact.

The [moment formula](../moment/README.md) gives
$$
 \partial_z\sum P_3 u^2\ \ge\ z(1-tv^2)/2 > \lambda z+\epsilon u
$$
for either $u$ by $u\le z$, $t\le1/4$ and the bounds on $v/z$. Also
$$
 \alpha=\partial_z u=2(1-tv^2)/D(q,z)^2,\qquad
 -\partial_z\log P_3=\frac{q[2-t(z^2+v^2)]}{u z D(q,z)^2}\le\gamma/u .
$$
For positive $q$ use $D\ge2$. For all signs $D\in[2-21/64,2+1/16]$ gives $.4\le\alpha\le.72$, with lower bound $.44$ after a split. The [certificate](verify.cpp) proves on every active branch for $j=c,d$
$$
 G_j-\alpha G_u+\gamma G/u < \lambda j+\epsilon u . \tag{1}
$$
This also holds on copying interiors. Summing with weights $P_3$ gives a strict lower bound $\lambda(z-j)$ on the derivative of the conditional value along the path. The same $\lambda$ applies to both ballots. Its integral is zero since $z,j$ interchange. All functions are continuous and piecewise rational, so integrating proves strict improvement. A path on a copying boundary can use the copying formula.

## Integer verification of (1)

Run `sh n7/sixthird/run.sh` from the project root. The verifier covers an enlarged domain in $(u,w,h,t,d)$ where
$$
 w=(1-k)/u,\quad h=(c-k)/u,\qquad
 0\le h\le w\le1/2,\quad 0\le t\le1/4,\quad 0\le d\le c=1-u(w-h).
$$
Here $k\ge1-u/2$ follows from $C\ge2$. Recover
$$
 M=(2-2tu^2)/(1+tku),\quad C=u+kM,\qquad
 t\le\min\{1/C^2,(1-2w)/(k(2+u))\}.
$$
The second bound rearranges $C\ge2$. All cuts only remove infeasible points.

Write $m=t(C+2u)$. Direct differentiation gives
$$
 -G_u=(M+(C-u)m)g + W(1-mk)g_k/M .
$$
Here $mk\le(C+2u)/C^2<1$. For the derivatives at fixed other arguments use
$$
\begin{aligned}
 g_k&=-(c-k)/(2c)+P_k(g_H-g_L)-P y_H H_k-Q y_L L_k,\\
 g_c&=(c-k)(1+k/c)/(4c)+Q_c(g_L-g_H)-P y_H H_c-Q y_L L_c,\\
 g_d&=P y_H(1-y_H)+Q y_L(1-y_L).
\end{aligned}
$$
All derivatives of $P,Q,H,L$ appear explicitly in the code. The upper bound on $\gamma G/u$ uses $(d-H)_+\le c-H=uh(1+tck)/F$. For the last summand of $g_d$, set $\beta=.385E^2/(16c)$. Then
$$
 Q y_L(1-y_L)\le\beta d
$$
by $s(1-s^2)\le 2/(3\sqrt3)<.385$ for $s=L/d\in[0,1]$, and zero otherwise.

Near $u=d=0$ when $y_H=0$, the last check avoids dividing by either small quantity. With $B=\alpha(1-mk)/M$, $\bar Q=hE/(4c)$ and $\bar g=h(c-k)/(4c)+\bar Q g_L$, the left side of (1) for $j=d$ minus $\lambda d$ is at most
$$
 u\left[\gamma W h^2/(4c)+\alpha(M+(C-u)m)\bar g
 +BW(-h/(2c)-\bar Q y_L L_k)\right]
 + d\left[W\beta-\lambda+W(\gamma\bar Q-BP_k)_+ y_L^2\right].
$$
This follows by collecting the $g_L$ terms. The code tests the two coefficients separately.

Every interval endpoint is an integer multiple of $2^{-24}$. Signed divisions round outward. The build traps signed overflow. The five initial intervals are the displayed coordinate ranges with $d\le1$ and the tabulated cap on $u$. Each unresolved box is bisected into two closed boxes. In code order $-1,1,0$ the check closes 822,231, 28,159 and 317,808 leaves respectively, with maximum depth 33. The [exact checks](check.py) compare the exchange directly and play no role in coverage.

**Limit of the result.** With six ascending abilities $(595,706,746,997,1000,2000)/10000$ the same exchange in the unsorted opening $452$ loses. Exact evaluation gives
$$
 10630399 <10^{12}[V_4(452631)-V_4(453621)]<10630400 .
$$
Both are strictly below $345621$. Thus an unconditional third–fifth exchange would be invalid.
