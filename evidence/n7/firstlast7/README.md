# Strongest fourth and lowest opener

For the companion case $e<x<d<c<z$ with $x<y<z$ and $x>1/2$,
see [the first–sixth proof](six.md) and run `sh n7/firstlast7/six.sh`.

Write $M=a_7$, $t=M^2$, and express abilities in units of $M$. Every order
$(x,y,z,1,c,d,e)$ with
$$
 1/2<x<y<z<1,\qquad x<e<d<z,\qquad e<c<1
$$
is strictly suboptimal. The two charts cover these words.

* [verify.cpp](verify.cpp) uses $c<z$ and covers
  `0156342`, `0156432`, `0256341`, `0256431`, `0356241`, `0356421`, `0456231`, `0456321`.
* [lowz.cpp](lowz.cpp) uses $z<c$ and covers
  `0146532`, `0246531`, `0346521`.

## Strict comparisons

Set $F=4(\rho-1/2)/M$. Use the [first–last test](../q1four/README.md#exchanges)
on the line $(x+s,y,z,1,c,d,e-s)$, $0\le s\le e-x$. Replace both end
coordinates by $[x_L,e_U]$ and require
$\inf\partial_1F>\sup\partial_7 F$. The second voter remains active since
$2y>1$. The [stopped recursion](../u7xy/README.md#accounting-for-third-vote-copying)
includes possible third and later copying, including both one-sided slopes
at switches. Consequently integration gives strict improvement by exchanging
the first and last voters.

Alternatively choose a fixed rival by the
[center method](../q1four/README.md#fixed-rivals-at-the-center). In the first
chart sort the midpoints of $e,y,c,d$ as $A,B,C,D$ and put $E=z$.
In the second chart sort all $y,z,c,d,e$ as $A,B,C,D,E$.
Break ties by original position. Compare
$$
(C,D,E,1,B,A,x),\quad (B,D,E,1,C,A,x),\quad (B,C,E,1,D,A,x)
$$
and in the first chart also $(C,D,E,1,A,B,x)$. Pick the largest certified
center gain and keep that permutation throughout the box. At the rounded
center $p$ use $F-1$ in the first chart and $F$ in the second, with
the same additive convention for both orders. For the difference $G$,
test
$$
 \inf G(p)+\sum_i\inf\big([\partial_i G](B)(B_i-p_i)\big)>0.
$$
The derivative slots follow voter identity, with $t$ in the fourth slot.
This segment test needs no other rank constraints on the box. Every
second ability is at least half the first, every third input is at most
$3/4$, and every fourth ability is one. Hence the cited recursion and
its denominator bounds apply throughout.

## Coverage and replay

Start all abilities other than the strongest in $[1/2,1]$ and $t$ in
$[0,1]$. For $j=4,5,6,7$ intersect the opener with $[j/8,(j+1)/8]$.
Propagate the rank constraints as weak inequalities and skip only empty
intersections. Every uncertified box splits into two closed children at a
strict interior grid point. The centered test starts at depth five and
the exchange at eight. Split priorities affect only traversal cost.
The inherited interval arithmetic rounds outwards at scale $2^{26}$
with signed overflow trapping. Every nonempty leaf must pass one strict
test.

| Chart | Visits | Maximum depth |
| --- | ---: | ---: |
| $c<z$ | 7,945,782 | 30 |
| $z<c$ | 3,807,654 | 29 |

From the project root run `sh n7/firstlast7/run.sh`.
Arguments `verify 4` or `lowz 4` select a single panel, replacing 4
by any $j$ above. The `diagnostics` argument checks 118 exchange enclosures
and 236 directional slopes against exact scores, including eight constructed
fifth-voter thresholds. These spot checks are separate from the proof.
