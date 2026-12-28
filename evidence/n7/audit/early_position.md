# Early positions

**No missing threshold found.** Set $p=a_6$, $C=a_7/p$, $t=p^2$, $q=a_5/p$. All comparisons below are strict against 3456210. [Independent checker](early_position.py) after the project and seven-voter gates

```sh
.venv/bin/python3 -B n7/audit/early_position.py --replay tmp/n7/independent_audit
```

| Domain and source | Opening ranks | Fresh leaves | Depth |
|---|---|---:|---:|
| [Analytical $C\ge2$](../late/early.md#L13) | 6 or any then 6 | — | — |
| [$[4/3,2]$](../early_two/verify.cpp#L191) | all 1,440 | 726,443 | 48 |
| [$[5/4,4/3]$](../early_lower/verify.cpp#L85) | all 1,440 | 868,814 | 34 |
| [$[6/5,5/4]$](../early_lower/sixths.cpp#L5) | all 1,440 | 4,911,217 | 36 |
| [$[9/8,6/5]$](../early_lower/first.cpp#L4) | 6 first, 720 | 809,117 | 37 |
| Same | 56, 120 | 10,398,281 | 42 |
| [$1<C\le4/3,\ q\le\min(1/2,2C/5,2/7+t/9+(C-1)/2)$](../early_close/verify.py#L38) | 56, 6 first, weak then 6 | 80, 95, 12,969 | 10, 11, 23 |

## Independent derivation

[Observation convexity](../opening/README.md#L40) follows from supporting slopes $\alpha\ge\beta\ge0$ with intercepts $\gamma\le\delta$. Their weighted minorant has curvature $(\alpha+\beta+3tu(\delta-\gamma))/(2h)$. Expanding signed support preserves its mean. Lowering scale expands magnitude support at fixed mean. Thus unrestricted gain $G$ is convex, nonnegative and decreasing to zero above all remaining abilities. Its chord bounds $zG(z)$ by maximizing $z(1-z)$.

* **Separated.** [Moment slopes](moment.md) give ADO the rearranged lower bound $(x^2+\beta b^2+\beta^2h^2)/4$, $\beta=11/16$. Following dissent, $v=k/b\ge\lambda=3/4$. For $k\ge h$, use $2h/b\le1+(h/b)^2$. Otherwise the saved second moment uses $1-(1+v)^2/4\ge(1-(h/b)^2)/2$. The resulting [margin](../late/early.md#L36) is minimal at $v=h/b=\lambda$ since $R'_5\le-1+2\lambda^4<0$ and $\beta^2>\lambda^4$.
* **Close.** $q\le2C/5$ forces copying between leaders. Raising residual abilities to $L$ at scale zero iterates $s\mapsto L^2/4+3s/4$. The [hand inequalities](../early_close/README.md#L103) cover $q\le3/11$. Independently reconstructed all three rational trees. Even across infeasible corners, $t(C^2+u^2)\le16/9+1/16<2$ and $K(-u,C)\le(4/3)/(2-19/48)<1$.
* **Stopping.** [Unanimity deduction](../early_two/verify.cpp#L119) uses actual ranks conservatively lowered to the weakest three. [Stronger deduction](../early_lower/verify.cpp#L11) appends the **same** pooled caps at the lower scale after each first decision. Backward induction dominates that extension by the uniform unrestricted tree. Dissent maps $(i,j)$ to $(j+1,i)$. Dropping uncertain dissent weakens subtraction. [Pooling](../early_lower/verify.cpp#L47) gives $n!/(n-j)!$ labels at stage $j$, with common lower endpoint of the weakest rank. All 64 reflected paths match [ADO’s live suffix](../early_two/verify.cpp#L53).

## Arithmetic and limits

[Fixed point](../early_two/verify.cpp#L12) uses $S=2^{26}$. Move the prior first at feasible parameters. Ability and scale endpoints then preserve direction since $tv^2<1$. The dissent denominators exceed $2/5$ after rounding. Weak updates stay below one or copy. For $v<h\le S$, the upward-rounded product $tv(h+v)$ in integer units is at most $2v$, so the rounded dissent posterior is at most $\lceil h/2\rceil$. [Future and missing](../early_two/verify.cpp#L94) choose opposite probability extrema. Conservative integer bound $512S^2<2^{63}$ allows 32 first-decision branches of weight below $8S$ and omitted gains at most $3S/4$, plus eight ADO terms below $10S$ each. Traps remain enabled.

Checked all counts against fresh pos01 and red01 logs. The 17,713,872 integer leaves remain computational. Remaining smaller ratios outside these rows require the separate seven-voter exclusions.

