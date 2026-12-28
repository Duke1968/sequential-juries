# Four candidates from thirteen eighths

**Theorem.** In the [seven-voter model](../README.md), suppose $C=a_7/a_6\ge13/8$. For zero-based ranks, write $\rho(o)$ for the probability that the majority is correct under fixed order $o$. Then
$$
 \max_{\pi\in S_7}\rho(\pi)
 =\max\{\rho(3456210),\rho(2456310),\rho(2356410),\rho(3456120)\}.
$$
Every maximizing order opens $3456,2456$ or $2356$. This equality gives representatives. Other completions can tie. The [selector](../core/select_order.py) returns the whole set by exact comparisons. No fixed family of fewer than four orders works throughout this region. [Each candidate wins uniquely](witnesses.md) at $C=13/8$ even with the same three strongest abilities.

## Proof

Use the [previous theorem](../four/README.md) for $C\ge7/4$. Below it write $p=a_6$, $t=p^2$ and divide abilities and biases by $p$. The [ten-opening theorem](../positions/threshold.md) forces every optimum to begin $x,y,1,C$ with $x<y<1$. If $8a_7\ge4a_6+2a_5+17a_4$, precisely the six completions of $3456$ maximize and we are done. Otherwise $y>15/32$.

Write $a<b<c$ for the three remaining abilities. By the [two-suffix theorem](../suffix_close/README.md) the best completion is attained by $cba$ or $bca$. This reduction preserves the prefix. In particular every winning prefix has a winning completion of one of those types.

1. If $cba$ wins, $x>b$ by the [first–sixth exchange](../first_d_close/README.md) and its [small-opening cases](../suffix_close/small.md).
2. If $bca$ wins, $y>c$ by the [second–sixth exchange](../second_d_close/README.md). In normalized units use $K(v,d)=(v+d)/(2+tv(d-v))$. The least absolute bias on a tie after four votes is
$$
 r=K(-K(K(-x/2,y),1),C).
$$
This is $+--+$ up to reflection, by the history bounds in the two-suffix proof. When $b\le r$, [copying dominance](../suffix/README.md#the-tied-case) makes $cba$ at least as good, so case 1 applies. If $b>r$ and $x<b$, the [first–sixth exchange for this suffix](../first_b_close/README.md) gives a strictly better order. Again $x>b$.

Consequently $b<x<y$. Thus the first two voters are an increasing pair from the top three of ranks $0,\ldots,4$. The only possible openings are $3456,2456,2356$.

For $3456$ retain both representatives. At $2356$ the inequality $y<c$ excludes $bca$ strictly. At $2456$ we have $b<x<c<y$. A $bca$ win with $b>r$ is impossible. For $b/c\le17/20$, the [weighted suffix comparison](../low_b_close/README.md) strictly favors $2456310$. For $b/c\ge17/20$, [promoting the sixth voter](../first_b_close/README.md#2-retaining-negative-seventh-losses) strictly favors $3456120$. This proves the maximum formula. All comparisons concern fixed sequences specified before voting.

## Exact ties and thresholds

Start with all maximizing representatives. For every winning suffix $cba$, apply the following tests in **physical units**, redefining $K(v,w)=(v+w)/(2+v(w-v))$. Include the indicated suffix if every positive-mass live history after vote four with magnitude $u<c$ meets its row.

| Additional suffix | 3–1 | 2–2, $v=K(-u,c)$ |
|---|---|---|
| $bca$ at $2456$ | Trailer favored and $u\ge b$ | $u\ge b$ and $v\ge b$ |
| $acb$ at any winning prefix | Trailer favored and $u\ge a$ | $u\ge a$, $K(u,c)\ge b$, and either $v\ge b$ or $K(-v,b)\ge a$ |

Indeed equality for $bca$ at $2456$ requires $b$ to copy on every tie. For $acb$ the two-suffix theorem requires $a$ to copy on every live history. Under these restrictions $cba$ weakly dominates on each history, so all incremental gains in the [conditional equality formula](../four/README.md#3-recovering-every-tie) must vanish. Magnitudes $u\ge c$ require no test. Lastly for each retained suffix $fgh$, include $fhg$ if and only if the signed bias toward the trailer just after vote five lies outside $(-g,h)$ at every live positive-mass history, by [last-pair sorting](../suffix/README.md). Equality at either endpoint allows the reversal.

As $a_1$ varies, the four scores have at most [37 distinct interior thresholds](pieces.md). Their comparisons are quadratic on each of at most 38 pieces. [Five changes of winner](switches.md) occur even with all six stronger abilities fixed.

## Verification

The proof uses integer interval certificates. [The driver](../run.sh) includes each module. Separate [exhaustive checks](../four/check.py) compare the four-score rule, including every tie, to 89 full scans, 31 with ties. The [opening tests](../positions/openings.py) compare the two selectors to 144 complete scans, 89 with ties. The [audits](audit.md) identify what the finite checks establish.

