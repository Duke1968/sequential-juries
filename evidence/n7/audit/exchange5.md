# Five voters · first–fifth exchange

[PASS] `.venv/bin/python3 -B n7/audit/exchange5.py` passed 212 exact checks. [Independent arithmetic](exchange5.py) recomputes the endpoint bounds, including the AV and BH maxima, without using rounded table entries.

[Claim](../../abbreviated/README.md#L59) for $x<w<\min(y,z)$ concerns $[V-V_{\rm ADO}]_+$. Set $X+W=x+w$, $X\in[x,w]$. [Q](open5.md) handles $y\le z/2$. For $z\ge1/2$, expanding the dissent square cancels $qk=(1-v)^2/4$, giving [BD](../../abbreviated/active/marginal.md#L3). With $D=2-tv(1+v)$, $m=1-v$,
$$4D^3G''/m=6D^2+6mDD'+2m^2(tD+D'^2).$$
The checker interpolates this numerator and the slope numerators exactly in $t$.

| Regime | Verified reduction |
|---|---|
| $z\le.59$ | [I](../../abbreviated/exchange/small-z.md#L11) gains $>.057X$ below $1/2$. [V](../../abbreviated/exchange/inactive.md#L28) costs $<.055W$. [Z](../../abbreviated/exchange/transition.md#L20) isolates confirmation above $1/2$, changing $W$ first at fixed opening. All four rows clear $.055$ plus confirmation. |
| $y>z$ | [AE](../../abbreviated/exchange/scale.md#L5) at $t\le1/4$ costs at most $.005X+.059W$. Otherwise [AR](../../abbreviated/exchange/direct.md#L125), [AS](../../abbreviated/exchange/direct-mid.md#L105) prove ADO dominance for $X+W\le.86z$. Restore unanimity after extending the fourth square. Split contraction in AS holds at fixed $M$. |
| Remaining $y>z$ | [AU](../../abbreviated/exchange/joint.md#L25) combines confirmation gains into $qpWv\beta(1+r)^2/8$ when $r\le1$. [Agreement](../../abbreviated/exchange/agree-cost.md#L18), [AV](../../abbreviated/exchange/highA.md#L27), [AW](../../abbreviated/exchange/lowA.md#L76) give $V_X>(.059-.0105t)(X-W)$, including inactive confirmation via AW’s chord. |
| $y<z$ | [BE](../../abbreviated/active/weak-first.md#L94) removes $x\le z/4$. [AX](../../abbreviated/active/outer.md#L41) leaves BJ’s small-scale constraints since $5/8<24/37$. [AY](../../abbreviated/active/direct.md#L74), [AZ](../../abbreviated/active/direct-mid.md#L78) handle $t>1/4$, $X+W\le.86z$, retaining strict margins across $z=.75$. |
| Remaining $y<z$ | [BF](../../abbreviated/active/confirm.md#L33) controls confirmation. [BG](../../abbreviated/active/agree-cost.md#L107) and [BH](../../abbreviated/active/highA.md#L44) apply for $W\ge z/2$. Below, [BJ](../../abbreviated/active/lowA.md#L78) includes $v=0$ and $r=1$. For $v>0,r>1$, [BI](../../abbreviated/active/no-fifth.md#L33) suffices since $b(W/z)T\ge.069/8>.006$ or $.1525(.0585)>.0088$. Thus $V_X>T(X-W)$ with BD’s constant $T$. |

[Continuity](../../abbreviated/common/README.md#L67) permits integration across copying and threshold switches. The integral of $X-W$ vanishes. No independent implication about the second–fourth exchange follows.
