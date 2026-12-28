# Conditional suffix theorem

[Sorting](../suffix/README.md#L5) leaves 2,520 orders. Only the signal model and quota four are needed.

**Pair.** Integrating the two densities from $-r/x$ gives probability $p=(x+r)D_x/(4x)$ and bias mass $(x+r)^2/(4x)$ for $|r|<x$. Equality copies. For $x>y$, $r\le-x$ kills both paths, $-x<r\le-y$ permits only $xy$, $r\ge y$ makes $y$ redundant.

For $|r|<y$, $k(r,y)<k(r,x)$. Before clipping set $M=(x+r)(yD_x+x+r)$. Then
$$16xy(D_x^2 P_{xy},D_x Q_{xy})=M(2D_x^2+(x+r)(yD_x-x-r),yD_x+x+r).$$
Cross-multiplication yields [both factorizations](../suffix/README.md#L38). $K(r)\ge K(|r|)>0$ termwise after regrouping. For $r\ge0$, $16>2(x^2+y^2)+12r^2$ gives $B>0$. For $r\le0$, first support increases weakly, second strictly by monotonicity. Past $k(r,x)=y$, $E'$ has positive increasing bracket starting at $(y+r)(1-yr)$. Hence strict bias-mass gain persists. The sorted posterior is smaller there, forcing larger probability.

**Propagation.** [Unanimity](../suffix/README.md#L76) has nonnegative Jacobian, $\partial_Q Q'\ge1/2$, strict for positive bias. Identity joins continuously at copying. Thus each inversion pays strictly exactly on reachable $-x<r<y$. A 3–1 equality requires every swap to tie.

**Copied ties.** For $u\ge c$ all copy. For $s\le u<c$ put $j=k(u,c),v=k(-u,c)$. The [gain decomposition](../suffix/README.md#L105) gives equality of $sct,cba$ exactly for
$$j\ge b\ \land\ [v\ge b\ \lor\ (t=b\land k(-v,b)\ge a)].$$
[Active tie loss](../suffix/README.md#L139) uses the second moment and $4-27z(1-z)^2=(1-3z)^2(4-3z)$ on $[0,1]$. When $k(-b,c)\ge b$, every ballot after $c$ copies. The loss then equals $F_x(u)/(4c)$.

[Exact checker](suffix_base.py) via `.venv/bin/python3 -B n7/audit/suffix_base.py` tests 28 identities, 560 pairs, 3,570 leads, 630 ties, exact seams and three fixed-prefix witnesses.
