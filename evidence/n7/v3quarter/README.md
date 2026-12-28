# Eight orders are necessary and sufficient when at least two voters are weak

Let $M=a_7$ and $q=\#\{i<7:2a_i\le M\}$. In the
[sequential model](../README.md), for every strict real ability vector with
$2a_2\le M$,
$$
 \max_{\pi\in S_7}\rho(\pi;a)=\max_{\pi\in\mathcal C}\rho(\pi;a),\quad
 \mathcal C=\{3456210,2456310,2356410,3456120,
 3465210,3564210,4563210,3465120\}.
$$
The fixed family is minimal even on $2a_3<M<2a_4$. An order outside it
can tie. The proof uses computer-assisted inequalities.

## Proof

When $q=2$, [the six-order theorem](../positions/two_weak.md) leaves exactly the six-list representatives with a final zero as candidates. The strongest-fourth ones suffice if $2M\ge3a_6$.

When $q\ge4$, the [four-weak](../four_weak/README.md) and
[five-weak](../half_four/README.md) theorems suffice. Take $q=3$.
Fix any maximizing order. If a voter copies on every live history,
the [six-list extension](../six_positions/seven.md) represents its
informative subsequence in a winning member of $\mathcal C$. Equality
at a copying threshold counts as copying. Otherwise this order is fully
informative. Apply the following exclusions to it regardless of ties.
The [ratio theorem](../four_close/README.md) disposes of $8M\ge13a_6$.
In remaining cases $a_6/M>8/13$.

By the [position theorem](../positions/README.md) the strongest acts
third or fourth. By [last-pair sorting](../suffix/README.md) we may
use a decreasing last pair. The [rank reductions](../positions/openings_seven.md)
force the second, third and fourth abilities to exceed half.
All letters from now on denote abilities divided by $M$.

* **Strongest third.** The [sixth voter](../late_high/README.md) is
  weak. A weak opener would force a [high fifth voter](../third_high5/README.md),
  excluded. The [increasing pair](../v3third/README.md) and
  [suffix restriction](../v3third/acb.md) leave prefixes $3465,3564,4563$
  with endings $210,120$. With ending $120$, exclude
  [$4563120$](../v3b0/README.md) and [$3564120$](../q3mid/README.md),
  using [the small-voter comparison](../v3bsmall/README.md) at the lower
  endpoint. This leaves exactly the four members with the strongest third.
* **Strongest fourth.** If the opening is all high, the
  [increasing triple](../v3front/README.md) and
  [suffix exclusion](../positions/final_three.md) leave $3456210,3456120$.
  Otherwise the [increasing](../v3late/README.md) and
  [decreasing](../v3reverse/README.md) comparisons force a high fifth
  voter. The [increasing middle pair](../v3high/README.md) gives $(x,y,z,1,c,d,e)$
  with $1/2<y<z$, $1/2<c$, $0<e<d\le1/2$, $0<x\le1/2$.
  The following disjoint cases exhaust the strict ranks.

| Relative ranks | Orders | Resolution |
|---|---|---|
| $x<d,\ c<z$ | $0356421,0456321,1356420,1456320$ | [Lower](../v3six/README.md) and [upper](../q3down/README.md) ranges of $d$ |
| $x<d,\ z<c$ | $0346521,1346520$ | [Mode 1](#mode-1) for $d\le1/4$ and [upper comparison](../q3up/README.md) for $d\ge1/4$ |
| $d<x,\ z<c$ | $2346510$ | [Third–fifth comparison](../v3promote/README.md) |
| $d<x,\ c<z$ | $2356410,2456310$ | Both belong to $\mathcal C$ |

The two $x<d$ cases allow $e>x$. The rival can vary with abilities
and is always fixed before the first signal. The comparisons use closed
intervals at all artificial seams, including $d=1/4$ and $d=1/2$.

## Minimality

Six [strict winner examples](../README.md) already satisfy
$2a_3<M<2a_4$. For $3456210$ take $(1,2,3,4,5,6,7)/10$.
For $2356410$ take
$(1,4,5,10,11,12,13)/52$. The advantage over the runner-up
$2456310$ exceeds $58/10^7$. The [sharpness check](../positions/q3sharp.py)
compares all 5,040 scores at each example. Thus every fixed sufficient
family on this domain must contain each member of $\mathcal C$.

## Exact selection

The [short selector](choose.py) now applies to the [full strict domain](../EIGHT_ORDERS.md). It evaluates at most eight scores and breaks ties in list
order. When $q=3$ and $2M\ge3a_6$ the strongest must act fourth, so
at most four suffice. For $q=2$ the corresponding counts are six and three.

From the repository root, `from n7.v3quarter.choose import choose`
imports the function. Its return value is an order and the exact
probability of correctness. For all tied winners use the
[full selector](../core/README.md). Run
`python3 -B -m n7.v3quarter.audit` for independent likelihood checks
of the short selector against exhaustive scans. Use `python3 -B n7/positions/q3sharp.py --all`
to check all eight witnesses by exact joint likelihoods.

## Mode 1

For $0<x<d\le1/4$, $0<e<d$ and $1/2<y<z<c$, compare against
$(x,y,c,1,z,d,e)$ and the three fixed orders
$$
 (y,z,c,1,d,x,e),\quad (x,z,c,1,y,d,e),\quad (d,z,c,1,y,x,e).
$$
Use the [promotion calculation](../v3promote/method.md) with its mode
1 permutation maps. The secant comparison keeps $e$ on both sides.
The center and direct comparisons use the first six voters of each rival,
ending with a descending pair. The last voter can be stronger than $x$.
The proof uses only that the rival's sixth ability $b_6$ satisfies
$b_6\le d$. Indeed for $r=e/d$ the seventh gain for this rival is at
least its gain at $r b_6$, by monotonicity in the seventh ability for
a fixed six-vote sequence. This justifies the optional terminal correction
even for a weakest opener. The other comparisons in the table are
independent of this numerical traversal.

In [verify.cpp](verify.cpp) take eighths $i=0,1$ of $x$ and $j=4,5,6,7$
of $z$ with $d\in[0,1/4]$. Start $y\in[1/2,1]$, $c\in[8/13,1]$
rounded down at the lower endpoint, and $t=M^2\in[0,1]$.
Contract $x\le d$ and $y\le z\le c$. Closed boxes share endpoints.
The eight products took 4,596,620 visits at maximum depth 33, with
964,641 centered, 128 direct and 1,333,545 secant acceptances.

Run `sh n7/v3quarter/run.sh` for mode 1 or append `diagnostics`
to run only the [independent likelihood checks](check.py). These passed
192 comparisons including 87 weakest openers and 576 directional bounds.
The [rank audit](../positions/three_weak.py) tests the combined list.
