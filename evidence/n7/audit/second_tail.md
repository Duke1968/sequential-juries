# Second–fifth and second–sixth

[Use](../three/README.md#L26) $y<c$. For $cba$ with $b<x$ use [second_c](../second_c/README.md) with $(c,d,e)=(c,b,a)$. For $bca$ use [second_d](../second_d/README.md) with $(c,d_0,e)=(b,c,a)$.

**Moment.** Put $v=x/2$, $R,S=K(\pm v,y)^2$, $P=P(v,y)$. For primes in $y^2$,
$$-P'(R-S)\le v^2/(4y^2)\le PR',\qquad R-S\le vy.$$
Thus [convexity](moment.md) pays for the negative secant from the upper endpoint. Remaining mean weight $\ge(1-tv^2)/4$ gives $M_y\ge(3-t)(1-tv^2)y/8$, also sufficient for second_d.

**Small $y$.** For [second_c](../second_c/README.md#L85), $J=Wg(c,k)=kE_+^2/(4c)$ with $E=cD-C+u$. On activity $0<E'\le1$, $0\le-Ek'/k\le7/9$. In [the curvature formula](../sixend/README.md#L46) the square costs $\le1/2$ and $E\le cD$ makes the remainder nonpositive. Thus $u^2/4-J$ extends evenly and convexly. [Averaging](observation7.md) bounds fifth difference by $(3+9t/16)vy/16<vy/5$. [Last-pair](last_pair.md) gain $\le9d/32$ supplies $27/2048$. For [second_d](../second_d/README.md#L29), [unstopped](observation7.md) bounds decrease from $111/160$. Sorted unanimity contracts gaps by $5/8$. Both strict comparisons pass including equality at the cuts.

**Source.** For mass $B$, prior $v$ and ability $b$ with negative derivatives $A,L,H$, active cost equals
$$m[A(b-v)/2+B(H(1-m)-L)],\quad m=(1-v/b)/2.$$
[Second_c](../second_c/verify.cpp#L89) averages conditional costs. [Second_d](../second_d/verify.cpp#L61) differentiates before rescaling. Sixth copies retain seventh ability even when $e>d$ on agreement. All crossing bounds include copying. Signed $2^{-24}$ endpoints round outward with overflow traps. Shared cuts cover both exchanges. The first uses four rectangles, the second $2wy\le y_0\le d$, $c+y_0\le y+d$. Linear derivative targets integrate to zero.

[Checker](second_tail.py) via `.venv/bin/python3 -B n7/audit/second_tail.py` passed 25 identities and eight exact profiles. Central second_c passed 6,547,837 leaves. Central full01 second_d passed 762,073 nodes, 381,037 leaves and depth 30. Its separate diagnostics passed scalar endpoints, 180 exact order comparisons and 94 tree derivatives, including 24 with $e>d$.
