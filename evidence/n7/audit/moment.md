# Three-observation second moment

**Verified on the strict domain.** [Moment, 3–5](../moment/README.md#L3) concerns unstopped observations. Before seven-voter quota four no path stops earlier. Appending the largest $c$ uses $\mathbb E|M_4|/2=c/4+\mathbb E M_3^2/(4c)$. Later gains remain separate.

## Primitive and scaling

[Signal integration](../regimes/separated.md#L11) alone supplies the input. Integrating over $[-v/b,1]$ gives state masses $m\pm d$, $m=(1+v/b)/2$, $d=b(1-v^2/b^2)/4$. Hence $p=m+vd$, $pr=vm+d$. Reflection and squaring give [§1, 15–45](../moment/README.md#L15), with $t=v^2$, $B=b^2$,
$$
h_B(t)=t+(B-t)(1-t)/(4-kt),\quad k=(B-t)/(1-t),\qquad t\le B<1.
$$
At $t=B$ the dissent mass vanishes. The slope jumps from $(3+B)/4$ to $1$. On the active side $k\in[0,1)$, so $0<h''\le40/27$. The derivative of $-W'_B$ is positive through $25/36$ by concavity in $k$, with endpoint numerators $8-8t-3t^2,5-4t-t^2$.

For squared physical unit $\theta$, $H_B(s)=h_{\theta B}(\theta s)/\theta$. Thus $H'_B\ge(3-\theta B+\theta^2B^2/4)/4$, including copying. This gives [gap, 102–113](../pair/gap.md#L102), [insertion](../late/early.md#L60) and the [boundary identity](../positions/boundary.md#L41). For [six-sort, 48–52](../sixsort/README.md#L48), $\theta B\le1/4$, $\theta s\le.04$ and activity give $11/16\le H'_B\le1-(1-.04)/4=.76$. The active curvature scales by $\theta$.

## Ordering

* [Opening, 49–75](../moment/README.md#L49). Jensen handles $x\le y/2$ strictly. Otherwise $R>0$, $m>d$. For $a>m$, $J_0>0$ forces $X>1/\sqrt2$. The displayed ratio exceeds $2(1+a/m)$ since $6>5$. This uses direct posterior substitution, independent of the four-vote sorting theorem.
* [Insertion, 77–83](../moment/README.md#L77). For $z<3x/4$ the terminal gain in units $z^2/4$ is at most $\max(11/36,8/27,5/18)<(9/16)^2$ by splitting at $y=3x/2$. Equality $z=3x/4$ belongs to the swap.
* [Swap, 89–135](../moment/README.md#L89). At $r\ge a$, including equality, the upper constant $2/(15\sqrt3)<5/64$ proves strictness. Otherwise $U<A$ persists down to $B=A$. Convex $-W_B$ orders the intermediate expectations because $p_Y'\le0$ and the upper endpoint bracket is at least $(1-t)/8$. The polynomial for $2/3-\ell$ has positive constant and nonnegative remaining terms.
* [Right derivative, 139–212](../moment/README.md#L139). At $v=0$ use the secant limit. Increasing $A$ from $U$ adds at least $(A-U)/2$ since $(1+h)^2/2\ge h^2$ absorbs the averaged derivative. At $A=U$, the secant exceeds $1-V$ by $\Delta V/[4-V\Delta/(1-V)]\le\Delta/15$. The $h\le1/4$ bound uses concavity. Above it $F$ is convex in $q$ at fixed $d$ by the displayed series bounds. Both endpoint slacks are positive. Thus $L'>G'$ and $L(A)=G(A)$.

[Independent checker](moment.py) passed 40 exact tests after the project gate. Run `.venv/bin/python3 -B n7/audit/moment.py`. No earlier certificate is required.

