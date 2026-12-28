# One weak voter opening with the strongest fourth

Normalize by $M=a_7$ and write $t=M^2$. The order
$$
 A=(x,y,z,1,c,d,e),\qquad
 0<x\le 1/2<y,z,c,d,e<1,\qquad e<\min(c,d),
$$
is strictly suboptimal. This removes forty words at $q=1$. There are five choices of $y$, four of $z$, and either order of the two largest remaining high abilities in positions five and six. No ratio restriction is needed.

## Exchanges

* **Mode 0, $y>z$.** On a box where the third ballot is active even after agreement, test the change to $(x,z,y,1,c,d,e)$. The condition is $z\ge K_t(x/2,y)$ where $K_t(s,h)=(s+h)/(2+ts(h-s))$. Use [the same active exchange](../q2middle/README.md#active-exchange), since $j=x/(2y)<1/2$, $r=z/y>1/2$ and the [weighted continuation](../seven_first/paths.md) permits every tail ability up to one. The [ordered-pair inequality](../six_midcopy/active.md#1-the-first-four-votes) concerns only the first four votes. The function `ex::activeY` transfers the box outwards from scale $2^{26}$ to $2^{24}$ and requires a strictly positive lower bound on the secant in $1-r$. The threshold uses the active limit.
* **Mode 1, $y<z$.** In a narrow range test the exchange to $(e,y,z,1,c,d,x)$. Write $S=4(\rho-1/2)/M$. For $0\le s\le e-x$ vary the first and last abilities as $(x+s,e-s)$. Throughout, the second ability exceeds half the first. Bound derivatives by the [stopped recursion](../u7xy/README.md#accounting-for-third-vote-copying), replacing both first and last intervals by $[x_L,e_U]$. If the lower bound for $\partial_1 S$ exceeds the upper bound for $\partial_7 S$, the exchange strictly improves. This test occurs only at depths at least ten with $e_U-x_L\le1/4$. The derivative intervals include both sides of copying boundaries.

First–last exchange can lose. For chronological abilities $14(48,51,52,100,99,97,53)/10000$ the incumbent beats it by more than $1/50000$ but loses to one of the next three rivals by more than $3/1000$ [in exact arithmetic](check.py).

## Fixed rivals at the center

For each box sort $y,z,c,d,e$ by their midpoints rounded down to the grid, breaking equalities by incumbent position. Let $a,b,f,h,k$ be those voters in that order. Try
$$
 (f,h,k,1,b,a,x),\qquad (b,h,k,1,f,a,x),\qquad (b,f,k,1,h,a,x).
$$
Mode 0 additionally tries the middle reversal even on boxes where agreement may make the third voter copy. Choose the best lower estimate at the center, then hold that permutation fixed on the box. No in-box rank order is assumed for these rivals.

All second abilities exceed half the respective opener. A third voter may copy. All third inputs are at most $3/4$, so $1-tu^2\ge7/16$ in the moment update at magnitude $u$. The fourth ability is one. Use the [score and derivative calculation](../u7xy/README.md#accounting-for-third-vote-copying) through seven in every order, including all tally stops. In mode 0 compute center values with the same recursion, which omits an additive constant one in both orders. Mode 1 uses the equivalent [gain sum](value.hpp) for the center alone. Begin with the first ability and add the expectation of $(h-u)_+^2/h$ at every subsequent live ballot of ability $h$ with incoming magnitude $u$. Take zero gain at $h=0$. A copy confirms with probability one at unchanged magnitude. Otherwise use [the ordinary observation update](../six_positions/bounds.md) with interval mixing, including both branches on boxes crossing a threshold.

Let $F=S_{\rm rival}-S_A$, $B$ the box, and $p$ its rounded center. Accept if
$$
 \underline{F(p)}+\sum_i\inf\left([\partial_i F](B)(B_i-p_i)\right)>0.
$$
The [driver](verify.cpp) returns each derivative to the original voter's coordinate, including a voter moving to or from last. The fourth slot carries the $t$ derivative. On a segment from $p$ to a feasible point, the stopped gain is continuous with both one-sided derivatives bounded at any copying switch. Thus integration proves the strict comparison throughout each accepted box.

## Coverage

Each mode begins with $x\in[0,1/2]$, $t\in[0,1]$, $z,c,d,e\in[1/2,1]$ and the four closed eighths of $y$ from half to one. Intersect the indicated middle order and $e\le\min(c,d)$. Test the active exchange in mode 0, or the first–last derivative in mode 1 when eligible. From depth five try the centered comparison. Split a largest adverse derivative term when available, otherwise a longest weighted edge in $(x,y,z,t,c,d,e)$ with weights $(4,6,7,2,5,5,4)$. Both children retain the cut endpoint. Every nonempty terminal box must pass a strict test. Arithmetic uses directed integers and traps signed overflow.

| Mode | Visits | Centered | Exchange | Maximum depth |
|---|---:|---:|---:|---:|
| 0 | 3,510,800 | 1,439,992 | 315,410 | 30 |
| 1 | 8,277,476 | 3,634,012 | 504,728 | 31 |

After separate mode traversals, a full replay of the combined driver reproduced every panel count and maximum depth, totaling 11,788,276 visits. Use `sh n7/q1four/run.sh` from the workspace root. Append `coverage` for the interval proof, or `m j` for mode $m$ and $j\le8y\le j+1$. The `diagnostics` option runs the ordered-pair coefficient test and [independent rational likelihood checks](check.py) of 238 center values and directional secants, 81 first–last comparisons, 115 active bounds including 30 threshold cases, and one exchange obstruction.
