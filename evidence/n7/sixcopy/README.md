# Sorting through a copying third vote

**Theorem.** Normalize by $p=a_6$, put $C=a_7/p\ge2$, $t=p^2$, and take an order $x,y,z,C,c,d$ with $0<x<y\le1$ and $0<d<c\le1$. Stop at four votes for either side or the end of the list, using the posterior favorite. Write
$$
 D(v,b)=2+tv(b-v),\qquad K(v,b)=(b+v)/D(v,b),\qquad P(v,b)=(b+v)D(v,b)/(4b).
$$
If $K(-x/2,y)\le z\le K(x/2,y)$ then **sorting the initial triple strictly improves value**. There is no lower bound on $x,y,z$.

If $z<K(-x/2,y)$, the third vote always copies. Deleting it weakly improves the score by removing a possible stop. In the resulting five-vote order the strongest acts third, which [strictly loses](../topfive/README.md) to some permutation of the five. Appending $z$ cannot reduce that better score. Thus no maximizing order of the six has $z\le K(x/2,y)$ with $x<y$.

## 1. Curvature and the cost of one early stop

Use the [six-vote continuations](../sixsort/README.md). With $u$ the magnitude after three votes, the score is
$$
 1/2+p(C/4+\mathbb E F_i(u)/(4C)),\qquad F_i(u)=u^2+H_i(u)
$$
with $i=0$ on unanimity, $1$ on agreement then dissent and $2$ after an initial split. On $[0,7/8]$ both $F_0-u^2/2$ and $F_2-u^2/2$ are convex by the [curvature calculation](../sixsort/weak.md#benefit-of-adding-the-small-voter-first). They are increasing since $H_i\ge0$ and $H_i(0)=0$. Also $F_2\ge F_0$ since continuing without stopping adds nonnegative gains. The calculation uses only support lines and applies independently of the opening abilities.

We will pay $F_2$ in place of $F_1$ once. By the [tail formulas](../sixsort/tails.md), their difference vanishes unless $\rho=(C-u)/(cD)<1$ with $D=2-tu(C+u)$. In that case it is at most
$$
 c^2 D^2\rho\,\frac{(1-\rho)^2(1+\rho)(1+L\rho)^2}{16[2+L\rho(1-\rho)]}\le u^2/16
$$
by increasing $d$ to $c$, where $L=tc^2\le t$. Indeed $cD(1-\rho)\le(1-2t)u$ and $(1-2t)(1+t)\le1$.

## 2. A comparison independent of the last three abilities

Divide the opening abilities by $y$, writing $X=x/y$, $w=z/y$, $T=ty^2$. In the rest of the proof $P,K$ use $T$. Compare $(X,1,w)$ to $(a,b,1)$ with $a=\min(X,w)$, $b=\max(X,w)$. Put
$$
 m=K(-X/2,1),\quad A=K(X/2,1),\qquad r=K(a/2,b),\quad s=K(-a/2,b).
$$
We have $m\le w\le A$. Write $p_0=P(X/2,1)$ and $f=P(a/2,b)$. These are the two distributions of magnitude and the corresponding continuation index.

| Old magnitude | Mass | Index | New magnitude | Mass | Index |
|---|---|---|---|---|---|
| $A$ | $p_0$ | 0 | $R=K(r,1)$ | $q_0=fP(r,1)$ | 0 |
| $B=K(m,w)$ | $p_1=(1-p_0)P(m,w)$ | 2 | $L=K(s,1)$ | $q_1=(1-f)P(s,1)$ | 2 |
| $E=K(-m,w)$ | $p_2=(1-p_0)P(-m,w)$ | 2 | $M=K(-s,1)$ | $q_2=(1-f)P(-s,1)$ | 2 |
| | | | $N=K(-r,1)$ | $q_3=fP(-r,1)$ | 1 |

Set $\phi_i(v)=F_i(yv)/y^2-v^2/2$. The following finite inequalities are proved in Section 3. First $\delta=p_0-q_0>0$. Put $J=(p_0 A-q_0 R)/\delta$. For every $h\ge0$,
$$
 q_1(L-h)_+ +q_2(M-h)_+ +q_3(N-h)_+
 \ \ge\ \delta(J-h)_+ +p_1(B-h)_+ +p_2(E-h)_+. \tag{1}
$$

Take supporting lines to $\phi_0$ at $A$ and $\phi_2$ at $B,E$ with nonnegative slopes. Their maximum is below $\phi_2$ and equals a constant plus a nonnegative combination of $(v-h)_+$, $h\ge0$, on the nonnegative axis. The masses in (1) have equal totals, so (1) applies to that maximum, using $J_+$ in place of $J$. If $\ell$ denotes the first line, then
$$
 q_0\phi_0(R)+\delta\ell(J_+)\ge q_0\ell(R)+\delta\ell(J)=p_0\phi_0(A).
$$
Thus the expected $\phi$ cannot decrease when the new last row uses $\phi_2$.

The increase in expected squared magnitude is at least $[(3-T)^2-4]w^2/64$. To see this, the [second-moment operator](../moment/README.md) in squared input is convex with slope at least $(3-T)/4$. The moment after $a,b$ is at least $b^2/4+(3-T)a^2/16\ge X^2/4+(3-T)w^2/16$. Applying Jensen through ability one proves an increase of at least $(3-T)^2w^2/64$ over $(X,1)$. Adding $w$ last to $(X,1)$ increases the moment by at most
$$
 (1-p_0)(w^2-m^2)/4\le w^2/16,
$$
since $1-p_0\le e=(1-X/2)/2\le m$, $w\le1-e$ and $4e(1-2e)\le(1-e)^2$.

Finally $N\le m\le w$ since $r\ge b/2\ge X/2$, and $q_3\le(99/128)/2<2/5$ since $a\le b\le1$. Half the moment increase more than covers the cost $q_3 N^2/16$, as $[(3-1/4)^2-4]/128>1/40$. This proves strict improvement.

## 3. Eleven polynomial signs

We have $N\le M\le L\le R$, $N\le m\le B$, $E\le B$, $E\le M$. For the last inequality, if $s\le m$ use monotonicity. Otherwise $1-s\ge1/2\ge w-m$ and $s(1+s)\ge m(w+m)$. It suffices to check (1) at $L,M,N$. Above $L$ its right side vanishes once the test holds there. Between consecutive knots the left side is linear and the right side convex. Below $N$ the left side increases at the full mass rate as $h$ decreases.

The [exact verifier](check.py) proves the following strict signs.

* $p_0>q_0$, $L>B$, $q_0(R-L)>p_0(A-L)$. These give (1) at $L$.
* Write $G(h)=q_1(L-h)+q_2(M-h)$, $D_0(h)=q_0(R-h)-p_0(A-h)$. For $h=M$, both $G(h)$ and $G(h)+D_0(h)$ exceed each of $0,p_1(B-h)$.
* For $h=N$ both expressions exceed each of $p_1(B-h),p_1(B-h)+p_2(E-h)$.

These comparisons give (1) exactly by expanding its positive parts.

All profiles lie in $0\le X\le1$, $(2-X)/4\le w\le(2+X)/4$, $0\le T\le1/4$. The two polygons cut by $w=X$ are covered using $i,j,k\in[0,1]$, $D_*=2(1-i)/5+2i/3$, $T=k/4$. The first is the triangle joining $(0,1/2)$ to the diagonal segment. The second joins that segment to the right edge.
$$
 (X,w)=(jD_*,(1-j)/2+jD_*)\quad\text{or}\quad
 ((1-j)D_*+j,(1-j)D_*+j(1+2i)/4).
$$
For the second formula at each fixed $X$, the admissible $i$ satisfy $D_*\le X$ and $j=(X-D_*)/(1-D_*)$. The two endpoint values of $i$ give the lower and upper edges, proving coverage.

Clear the positive denominators of the displayed tests. Substitute $i=I/(1+I)$ and likewise for $j,k$, multiplying by the corresponding powers of $1+I,1+J,1+K$ through each degree. Every coefficient in the full degree box is positive, so endpoint faces are covered too. In each polygon the counts are $324,500,1014,405,1792,2023,4356,2023,4356,1350,3200$. These are computer-assisted integer checks. The separate [diagnostics](probe.py) have no role in the proof.
