# A high opening voter when the strongest votes third

**Theorem.** Write any maximizing order as $M(x,y,1,w,c,d,e)$ with
$M=a_7$ and $t=M^2$. Then $\max(x,y)>1/2$.

The [fourth voter](../seven_thirdlow/README.md) also exceeds $1/2$.
Thus if $2a_4\le M<2a_5$, the first four positions contain all three
strongest voters, even in a tied optimum. The theorem leaves open which
of $x,y$ is high.

## Reduction

Suppose $x,y\le1/2$. A copier among the last four can be deleted,
giving a [maximizing six-list](../seven_thirdlow/copier.md) and hence
$y>2/3$ by the [six-list bound](../six_wtail/README.md). The first three
are informative by the same copier argument. Thus all seven are informative.

* $2y>x$, and $y>1/3$ or $x+2y>1$ by the
  [weak opening test](../third_pair/README.md). Hence $y>1/4$.
* $d>e$ by [last-pair sorting](../suffix/README.md). If $d<e$,
  informativeness of $d$ gives a live history of magnitude below $d$
  and strict improvement there. The [spacing bound](../suffix_all/README.md)
  yields $15e\le7c+8d$, automatic for $c\ge e$.
* $\max(w,c,d)>2/3$ by the [position theorem](../third_halves/README.md),
  and $\max(c,d)>1/2$ since [at most two high voters](../seven_twohigh/README.md)
  would force the strongest fourth.

Use case 0 for $c>1/2$, with unrestricted $d$. Use case 1 for $c\le1/2$,
$d>1/2$. In both cases $w>1/2$.

## Conditional exchange

For $d\le5/8$ and $w\ge W$ use a single fixed rival $M(x,y,w,1,c,d,e)$,
with $W=13/16$ in case 0 and $W=7/8$ in case 1. In units of $M$ the
magnitude after agreement is at most $(y+x/2)/2\le3/8$ and after a split
at most $y/2\le1/4$. Thus votes three and four use active formulas in
both orders, since even a confirmation by the strongest leaves at most $11/16$.

[The exchange verifier](exchange.cpp) certifies a strictly positive
conditional difference divided by $1-w$ for each outcome.
It uses the [secant identity and continuation bounds](../seven_twohigh/exchange.md).
The continuation argument works for $c,d,e\le1$ and $d\ge e$. The
derivative recursion sets remaining gain to zero when $d$ copies
because $e\le d$. The other recursion uses [mass-to-magnitude bounds](../seven_first/paths.md)
for $0<h\le1$, since the confirmation derivative is at most $3/(4h)$.
Both include one-sided limits at copying thresholds.

Use $[0,3/8]$ or $[0,1/4]$ for starting magnitude,
$[W,1]$ for $w$, $[0,1]$ for $t$, and the case intervals for $c,d$,
truncated at $5/8$ for $d$. Start $e$ in $[0,5/8]$.
Bisect using weights $(5,6,1,3,3,2)$ in magnitude, $w,t,c,d,e$.

## Direct comparison

[The direct verifier](direct.cpp) covers $w\le W$ or $d\ge5/8$.
Start with $x\in[0,1/2]$, $y\in[1/4,1/2]$, $w\in[1/2,1]$,
the two case intervals, and $e,t\in[0,1]$. Intersect with the necessary
inequalities above. In particular $y\ge\min(1/3,(1-x)/2)$ and $x\ge1-2y$
when $y\le1/3$. Round lower endpoints down. At $w=W$ or $d=5/8$,
any boundary omitted by propagation is covered by the exchange.

Use [the direct test](../third_pair/README.md#remaining-boxes) for
$M(x,y,1,w,c,d,e)$. It bounds unstopped gain above, subtracting
a lower bound on omitted observations after the first majority.
The rival prefixes are $3456,345621,245631,235641,346521$.
Each lower bound accounts for stopping, with a posterior-favorite decision
at the end of the prefix. Continuing the rival can only improve it.
Bisect with weights $(1,2,10,6,4,1,1)$ in $x,y,w,c,d,e,t$.

## Replay

Run `sh n7/q4third/run.sh`. Each verifier uses outward integer arithmetic
with signed overflow traps, shared midpoints and strict comparisons.
The units are $2^{-24}$ in the exchange and $2^{-26}$ in the direct test.

| Case | Exchange on split, visits / depth | Exchange on agreement | Direct |
|---|---:|---:|---:|
| 0 | 11,721,001 / 30 | 3,155,915 / 30 | 13,177,221 / 40 |
| 1 | 10,966,549 / 33 | 508,339 / 26 | 15,703,757 / 42 |

[Separate diagnostics](check.py) scan all 5,040 orders for each of
54 rational profiles, covering 11,376 excluded words. The best excluded
order on each profile is checked by joint likelihoods and gain recursion.
