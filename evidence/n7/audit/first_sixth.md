# First–sixth exchanges and three orders

[Ordered](../ordered/README.md) and [two completions](third_last.md) precede [three](../three/README.md#L22). [Large ratios](../lower_open/README.md), [wedge](../weakfive/wedge.md) and [small pair](../smallpair/README.md) leave $2\le C<2.46$, $y>12/17$ for rival prefixes.

| Condition | $cba$ | $bca$ |
|---|---|---|
| $y<c$ | [first_d](../first_d/README.md) if $x<b$, [second_c](../second_c/README.md) otherwise | [second_d](../second_d/README.md) |
| $y>c$, $x<b$ | first_d | [first_b](../first_b/README.md) |
| $b<x<c<y$ | keep 2456310 | Copying dominance, else [low](../low_b/README.md) or [high](../first_b/high.md) meeting at $17/20$ |
| $c<x<y$ | keep 3456210 | keep 3456120 |

**[Through five](../first_d/verify.cpp#L69).** [Moment](moment.md) slopes twice give $(3-t)^2/64$. [Curvature](../sixend/README.md#L45) uses $[u(1-t(2+u))]'>0$, $49/288<.171$. Below and at $1/16$, $(PK)''=1/2$ gives the checked expression. Squared gain joins differentiably. Add $\epsilon u^2$ before [averaging](observation7.md) and pass to zero for weak convexity.

**[Tail](../first_d/verify.cpp#L82).** Signed margin after five is $1-lj(1+i)=-i$ on six live triples. Only sign $i$ continues. Weak $K_v\le2/3$ by splitting prior signs. Thus the active sixth secant is positive. New confirming copies have $s\le r$ when $i=1$. Positive seventh loss increases with terminal ability by the decreasing ratio $(e-g_1)/(e-h)$. Raise it to $d$, or $b$ in [first_b](../first_b/verify.cpp#L116). No seventh exchange is required.

| Source | Check |
|---|---|
| first_d | Code uses $W/4$. Dissent $P/\beta=zD^2/4$ avoids division near zero. Shared subintervals cover $z$. |
| [High](../first_b/high.cpp#L95) | Restores copied magnitude. Keeps quadratic cost. Signed fifth loss includes zero if old inactivity possible. |
| [Low](../low_b/verify.cpp#L59) | $H''<0$ since $d<B/2$. Clipped straddles include zero. Both tie probabilities cost at most $.48$ times trailer mass. |

All use outward signed $2^{-24}$ arithmetic, overflow traps and shared cuts. Central first_d verified 518 and 638,249 leaves. The first_b replay reproduced both 518-leaf curvature tests, 1,721,885 exchange leaves and 4,672,998 high-range leaves. The three low_b replays closed 4,587, 11,201 and 3,436 boxes at respective depths 26, 26 and 32.

[Equality](../core/select_order.py#L305) follows [suffix](suffix_base.md) including copied endpoints. [Checker](first_sixth.py) via `.venv/bin/python3 -B n7/audit/first_sixth.py` passed 21 identities and all ten prefix pairs. Direct density integration with $2^{-128}$ outward integer bounds isolates each witness against 5,039 rivals. Exact state ratios attain all 18 [quadratic knots](../three/weakest.py#L24).
