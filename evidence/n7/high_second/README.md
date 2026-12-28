# A high second voter when the strongest acts third

**Theorem.** In every maximizing order $M(x,y,1,w,c,d,e)$ with $M=a_7$, both $y>1/2$ and $w>1/2$. In particular, two of the three other voters in the first four are above half.

**Reduction.** The [fourth-voter theorem](../seven_thirdlow/copier.md) gives $w>1/2$. Suppose $y\le1/2$. The [opening theorem](../q4third/README.md) gives $x>1/2$. A deterministic second voter would put the strongest second after [deletion](../seven_thirdlow/copier.md). A later copier would give an optimal six-list with $y\le1/2$, contradicting [the six-list bound](../six_wtail/README.md). Thus all seven are informative.

By [the low-tail case](../q4thirdinc/README.md), $\max(c,d)>1/2$, using $d>e$ by [last-pair sorting](../suffix/README.md). Further necessary conditions are
$$
 y>x/2,\quad y>1/3\ \text{or}\ x+2y>1,\quad
 \max(x,w,c,d)>2/3,\qquad15e\le7c+8d
$$
by informativeness, [the weak opening test](../third_pair/README.md), [the ratio theorem](../third_halves/README.md) and [spacing](../suffix_all/README.md), respectively. If $x\ge2/3$ and $w\ge7/8$, [opening exchange or direct comparison](../seven_thirdinc/README.md) excludes $x>y$.

Use two cases throughout. Case 0 has $1/2\le c\le1$ and $0\le d\le1$. Case 1 has $0\le c\le1/2$ and $1/2\le d\le1$. All the inequalities used in enclosures are relaxed outwards.

## High fourth and small sixth

Suppose $w\ge7/8,\ d\le5/8,\ x\le2/3$. Exchange voters three and four, keeping the same suffix. Agreement gives magnitude at most $(x/2+y)/2\le5/12$ and a split gives at most $y/2\le1/4$. Thus both orders are active at both positions, since even strongest confirmation leaves at most $17/24<7/8$.

The [conditional comparison](../seven_twohigh/exchange.md) uses only the initial magnitude, lead, scale $t=M^2$ and the four remaining abilities $w,c,d,e$. The [split calculations](../q4third/README.md#conditional-exchange) cover these ranges already. For agreement the [new check](exchange.cpp) extends the initial magnitude to $7/16$ in case 0 and $5/12$ in case 1. Truncate $d$ at $5/8$. Start $e$ between 0 and $5/8$ in case 0 and between 0 and 1 in case 1, intersecting with $e\le d$. The benefit divided by $1-w$ is strictly positive on both histories. This is one fixed rival.

## All other cases

The [direct comparison](direct.cpp) invokes the [original through-six test](../third_pair/README.md#remaining-boxes) unchanged. With $t\in[0,1]$ and $e\in[0,1]$, use the following products. Each begins with $y\in[1/4,1/2]$. Intersect with the necessary conditions above. In the upper bound only, raise $e$ to $\min(d,e_{\rm hi})$ and subtract the loss at first majority from the unstopped upper bound. The rival uses sorted endpoints of the original abilities and lower bounds through four or six. Any strict advantage suffices. Bisect the largest weighted width in $x,y,w,c,d,e,t$ with weights $6,3,8,4,3,1,1$.

| Panel | Case | $x$ | $w$ | Extra cut | Visits | Depth |
|---|---:|---|---|---|---:|---:|
| 0 | 0 | $[1/2,1]$ | $[1/2,7/8]$ | | 29,615,959 | 44 |
| 1 | 1 | $[1/2,1]$ | $[1/2,7/8]$ | | 5,914,472 | 42 |
| 2 | 0 | $[1/2,2/3]$ | $[7/8,1]$ | $d\ge5/8$ | 26,605,625 | 35 |
| 3 | 1 | $[1/2,2/3]$ | $[7/8,1]$ | $d\ge5/8$ | 8,718,353 | 34 |

## Replay and limits

Run `sh n7/high_second/run.sh`. Direct arithmetic rounds out on a $2^{-26}$ grid. The agreement tests use a $2^{-24}$ grid and weights $5,6,1,3,3,2$ for magnitude, $w,t,c,d,e$. They took 5,898,475 and 1,247,923 visits at depths 30 and 28. All C++ tests run with signed overflow trapping. The [separate diagnostics](check.py) cover 54 full scans, 162 direct losses and 54 successful exchanges by two likelihood methods.

Opening reversal alone fails. At $3(2505,4490,4500,5006,5008,9997,10000)/10^6$, the order $4063251$ beats $0463251$ by more than $0.00020$. Nevertheless $3456210$ beats $4063251$ by more than $0.00114$.
