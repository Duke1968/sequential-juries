# The second voter is high before the strongest when the tail is low

**Theorem.** Let $M=a_7$ and let $M(x,y,1,w,c,d,e)$ be any maximizing
order with $\max(c,d,e)\le1/2$. Then $y>1/2$.

In particular, if $2a_4\le M<2a_5$, a maximizing order with strongest third
has an increasing first pair. In zero-based ranks it starts $i465$ or $i564$
for $i\in\{0,1,2,3\}$. This includes all ties.

## Reduction

Suppose $y\le1/2$. The [opening bound](../q4third/README.md) implies $x>1/2$
and the [fourth voter](../seven_thirdlow/README.md) satisfies $w>1/2$.
All seven are informative. Indeed a second voter always copying would by
[deletion](../seven_thirdlow/copier.md) put the strongest second in a
[six-vote optimum](../six_positions/README.md). Any copier after the strongest
would give a [six-list with $y>2/3$](../six_wtail/README.md).

Thus $2y>x$ and $y>1/4$. We have $\max(x,w)>2/3$ by the
[position theorem](../third_halves/README.md). Use $d>e$ and $15e\le7c+8d$
by [last-pair sorting](../suffix/README.md) and
[spacing](../suffix_all/README.md). Write $t=M^2$.

## Exchange

For $x\le3/4$, $w\ge13/16$ fix the rival $M(x,y,w,1,c,d,e)$.
On agreement the normalized magnitude is at most
$(x/2+y)/2\le7/16$, and on disagreement it is at most $y/2\le1/4$.
After either voter three the magnitude is at most $23/32<13/16$.
Thus both orders use active formulas through four.

[The secant tests](../seven_twohigh/exchange.md) bound the conditional
improvement divided by $1-w$ on each outcome. Use the same
[continuation recursion](../q4third/README.md#conditional-exchange),
including the one-sided bounds at copying thresholds.
[The exchange verifier](exchange.cpp) uses magnitude ranges $[0,7/16]$
and $[0,1/4]$, $w\in[13/16,1]$, $t\in[0,1]$, $c,d,e\in[0,1/2]$
and respective splitting weights $(5,6,1,3,3,2)$.
Both outcomes give strictly positive improvement.

## Direct bounds

[The remaining charts](direct.cpp) use $y\in[1/4,1/2]$, $c,d,e\in[0,1/2]$,
$t\in[0,1]$, and the following ranges.

| Case | $x$ | $w$ |
|---|---|---|
| 0 | $[1/2,3/4]$ | $[1/2,13/16]$ |
| 1 | $[3/4,1]$ | $[1/2,1]$ |

Propagate the necessary restrictions above, rounding lower bounds down.
Use the [direct comparison](../third_pair/README.md#remaining-boxes).
It computes an upper bound for the incumbent from the unstopped score
and a lower bound on lost gains at the first majority. Raise the last
voter to $\min(d,e_{\rm hi})$ only for this upper bound. The rivals use
sorted original endpoints for stopped lower bounds on $3456,345621,245631,
235641,346521$, each of which can only gain from later votes.
A strict separation by any rival ends a box. Bisect in $x,y,w,c,d,e,t$
using weights $(6,2,8,3,2,1,1)$ and share the midpoint.

## Replay

Run `sh n7/q4thirdinc/run.sh`. Outward integer units are $2^{-24}$
for the exchange and $2^{-26}$ for direct comparisons. Both use signed
overflow traps and reject unresolved boxes.

| Test | Visits | Maximum depth |
|---|---:|---:|
| Exchange, split | 7,050,768 | 35 |
| Exchange, agreement | 4,370,172 | 32 |
| Direct 0 | 3,187,675 | 34 |
| Direct 1 | 10,587,813 | 36 |

[Independent diagnostics](check.py) scan all 5,040 orders on 54 rational
profiles, compare 2,592 excluded words, cross-check the leading excluded
order by joint likelihood and gain recursion, and test 144 exact exchanges.
