# Early placement of the strongest voter

**Theorem.** Normalize the five distinct abilities by their maximum $c$, so the ranks are $p<q<r<Y<1$. Write $t=c^2$ and $V=(\rho-1/2)/c$. ADO $(r,Y,1,q,p)$ strictly dominates

* every $(x,1,h,z,w)$ with $Y\le 1/2$ and $z>w$,
* every $(1,x,h,z,w)$ with $x\le 1/2$ and $z>w$, even when $Y>1/2$.

Only the first assertion is needed here. The second provides an additional check on the opening exchange. Both arguments use only scalar inequalities. The [symbolic checks](check.py) are optional.

## Common estimates

With incoming normalized posterior magnitude $u<b$, the voter of ability $b$ yields signed posteriors $v_+$ and $-v_-$ relative to the incoming sign, with
$$
D_\pm=2\pm tu(b\mp u),\qquad v_\pm=(b\pm u)/D_\pm,\qquad P_\pm=(b\pm u)D_\pm/(4b).
$$
Thus $\mathbb E v_\pm=(b^2+u^2)/(2b)$ for the **magnitude**. Herding preserves the posterior.

**ADO reserve.** Set $R=tr^2$, $U=tY^2$, $H=64-(16+4U)R+R^2>0$ and $N=48-16U+4U^2-(8+U)R$. The third voter is always active. Substituting $b=Y,u=r/2$ above and retaining just the expected half magnitude after three votes gives
$$
 V_{\rm ADO}\ge \frac{1+\mathbb E v_\pm^2}{4}
 =\frac14+\frac{Y^2}{16}+\frac{r^2 N}{16H}
 > \frac14+\frac{Y^2}{16}+\frac{(3-U)r^2}{64}. \tag{1}
$$
Indeed $4N-(3-U)H=16U^2+R[16-8U-4U^2-(3-U)R]>0$. The suffix gains below are nonnegative. The last lower bound also holds with $Y,r$ replaced in its two numerator squares by **any two distinct remaining ranks** in either order, keeping $U$ fixed.

**Suffix gain.** At a 2–1 split let $s$ denote signed bias toward the majority, $k=|s|$. Write the conditional value as $k/2+G(s)$. If $k\ge z$, $G=0$. Otherwise, with $A=z-s$, $D=2-ts(z+s)$ and $b=wD$,
$$
 G(s)=\frac{(z-k)^2}{4z}+\frac{A(b-A)_+^2}{16zb}. \tag{2}
$$
The first gain comes from the fourth vote. Only a dissent, of mass $AD/(4z)$ and magnitude $A/D$, lets the fifth voter add $(w-A/D)_+^2/(4w)$. At fixed $A$ the correction increases weakly in $b$.

## Strongest second

Let $L=\max(h,z)\le 1/2$. After the second vote, agreement gives magnitude at least $1/2$ since $t(1-x/2)\le2$. Thus the remaining votes can improve upon the second-vote value $1/4+x^2/16$ only after disagreement, of probability $P\le(2-x)/4$ and magnitude
$$
 u=\frac{1-x/2}{2-t(x/2)(1+x/2)}
 \ge\frac12-\frac x4+\frac{tx}{8}(1-x^2/4)
 \ge\frac12-\frac x4(1-15t/32).
$$
If $u\ge L$ all remaining voters herd. Otherwise put $d=1-u/L$. Since $u\ge3/8$ and $(L-u)/L^2$ increases for $L\le2u$,
$$
 0<d\le1/4,\qquad d/L\le 2-4u\le x(1-15t/32). \tag{3}
$$

The tally is tied, so the third vote yields a 2–1 majority aligned with the new posterior. In (2) take $s=k$ and bound $b\le 2z$. This gives
$$
 G(k)\le z g(k/z)\le Lg(k/L),\qquad g(n)=(1-n)_+(3-n)^2/32.
$$
The last step uses $g\ge0$, $g'\le0$ off the kink. Hence an upper bound on the remaining value at signed posterior $v$ after the third vote is
$$
 W(v)=|v|/2+Lg(|v|/L).
$$
This even function is convex. Its right derivative at zero is $1/32$, its curvature on $(0,L)$ is $(7-3v/L)/(16L)$, and the slope jumps upward at $L$.

We may therefore increase $h$ to $L$ in the expectation of $W$. Indeed, for $h>u$ both $v_\pm$ increase with $h$ since their derivatives are $2(1-tu^2)/D_\pm^2$. The signed support expands while its mean stays $u$. The chord of $W$ on the larger interval majorizes $W$ on the smaller one, including the herding point mass.

For this enlarged voter, $v_-/L\ge d/2$, $v_+/L\ge 1-(1+t/4)d/2$, and $P_-\le d/2$. The first lower bound is smaller, so its gain bound is larger. The conditional gain over $u/2$ is at most $Lf$, where
$$
 f=\frac{d^2}4+(1-d/2)g\big(1-(1+t/4)d/2\big)+(d/2)g(d/2).
$$
Expanding yields
$$
 \frac fd=\frac{13+t}{64}+\frac{68+4t+t^2}{512}d
 +\frac{256-80t-4t^2+t^3}{16384}d^2
 -\frac{128+48t+12t^2+t^3}{32768}d^3
 \le\frac{243}{1024}+\frac{37t}{2048}<\frac14+\frac t{48}.
$$
Here $d\le1/4$, $0\le t\le1$. By (3) and $xP\le3/16$,
$$
 PLf\le L^2\frac3{16}(1-15t/32)(1/4+t/48)
 \le L^2\frac{3-t/4}{64}.
$$
Equation (1) applied to $x,L$ suffices since $U\le t/4$.

## Strongest first with a herding second voter

The first two votes agree with magnitude $1/2$. If $h\le 1/2$ the verdict is fixed and $V=1/4$. Else write
$$
 e=h-1/2,\qquad D_0=2-t(h+1/2)/2,\qquad k=e/D_0.
$$
Only third-vote dissent, of probability $eD_0/(4h)$, leaves a live tally, with posterior against the leader. Thus
$$
 V=\frac14+\frac{e^2+eD_0G(-k)}{4h}.
$$
By (1) applied to $h,z$, it suffices to prove
$$
 eD_0G(-k)\le B+\frac{h(3-t)}{16}z^2,
 \qquad B=h^3/4-e^2=(1-h)(-h^2+3h-1)/4\ge0. \tag{4}
$$
Assume $k<z$, put $n=k/z$. Bounding $b$ in (2) by $z[2+tk(z-k)]$ gives
$$
 G(-k)\le \frac{z(1-n)^2}{32}[8+(1+n)(1+tkz)^2]\le\frac{9z}{32}. \tag{5}
$$
The last inequality uses $tkz\le n$ and $(1-n)^2[8+(1+n)^3]\le9$ by expansion.

* For $1/2<h\le7/10$, the left side of (4) is at most $9ez/16$. Completing the square gives $9ez/16-hz^2/8\le81e^2/(128h)\le B$. The second inequality is $h^4/e^2\ge4h+81/32$. Its left side decreases up to $h=1$ and the inequality holds at $7/10$.
* For $7/10\le h\le1$, use the first bound in (5), $e=nzD_0$ and $kz\le e/D_0$. Since $n(1-n)^2\le4/27$ and $n^2(1-n)^2\le1/16$,
$$
 \frac{32eD_0G(-k)}{z^2}
 \le \frac75 D_0^2+\frac9{40}(2D_0te+t^2e^2)
 \le \frac{28}{5}-2t.
$$
Indeed $D_0^2\le(2-t/2)^2\le4-7t/4$ and $2D_0te+t^2e^2\le2t$. Finally $B+3h/16-7/40$ is concave on this interval and positive at both endpoints. Together with $B\ge0$ and $z^2\le1$, this yields $B\ge (7/40-3h/16)z^2$, proving (4).
