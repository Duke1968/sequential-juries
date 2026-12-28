# Strongest fourth, $C\ge2$

[Two completions](../thirdlast/README.md#L3) follow from [suffix sorting](../suffix/README.md#L76) and both certificates. [Ordered opening](../ordered/README.md#L22) is downstream. The maximum concerns the **whole prefix**. Individual ties can prefer other completions.

**Histories.** Confirmation by $C$ ends observation. An absent split removes both relevant ties. Third copying removes only the second. Monotonicity, including copying, gives $h\le r\le R$. In $p$ units $s\le3/4$ implies
$$r\ge K(-3/4,2)=5/[8(1-33t/32)].$$
Rescaling to $c$ raises magnitudes and decreases $t$. [Mass ratio](../thirdlast/README.md#L21) uses $s-s'\le m$, log slope $\le4/5+(7/8)/(2-33/64)<2$.

**Continuation.** Without active ties sorting gains strictly on any informative lead. Otherwise use one $\lambda$. For $R<a$ interpolate from $\lambda_R\ge\lambda$ to zero. For $a\le R<1$, [copying](../suffix/README.md#L105) and Jensen give $S_R\ge-L$. Tangent supports are convex with slope $\ge11/64$ above $5/8$. The polynomial surplus is $u(8-15u-9u^2)/16\ge0$. At $R\ge1$ gains vanish. The first tie pays strictly. For a favored leader $a\le d$ leaves $A$ powerless. Otherwise the gain has log slope $\ge4-4/3-1/6-1/2>0$.

**Source.** [Trailer](../thirdlast/verify.cpp#L54) adds credit only under both strict indicators via $1ab$ then sorting. [Ties](../thirdlast/verify.cpp#L74) clip only descending confirmation. Both gap slopes take the larger of the raw secant and $-(1-J_0)/(1-a)$. Zero weight bypasses division near $k=1$. [Traversal](../thirdlast/verify.cpp#L125) intersects $u\le v$ or $t\le1-5/(8r)$ outwardly. Shared midpoints, signed floor and ceiling, checked positive divisors, overflow traps and strict acceptance hold.

| Evidence | Result |
|---|---|
| [Exact checker](third_last.py) via `.venv/bin/python3 -B n7/audit/third_last.py` | 29 identities, 480 prefixes, threshold likelihoods |
| [Central replay](../thirdlast/run.sh), full01 | 11,886 trailer and 1,767,603 tie leaves |
