# The opening pair increases when both the first and fourth voters are strong

**Theorem.** Consider any optimal order with seven informative voters, written $(x,y,1,w,c,d,e)$ in units of $a_7$. If $x\ge 2/3$ and $w\ge7/8$, then $x<y$, including at a tie for optimality.

**Proof.** For $y<x$ write $y=rx$. Informativeness implies $r>1/2$. The [comparison formulas](secants.md) test the advantage of reversing these two voters and the strict superiority of fixed rival prefixes. Every accepted box satisfies at least one strict comparison. The tests require no assumption about the eight candidate orders.

## Certified regions

All charts start with $x\in[2/3,1]$, $r\in[1/2,1]$, $w\in[7/8,1]$ and $d,e,t\in[0,1]$, where $t=a_7^2$. Chart $3q+s$ imposes $q/4\le c\le(q+1)/4$. For $s=0,1,2$ the tail orders are $e\le d\le c$, $e\le c\le d$, $c\le e\le d$, respectively. In the last case cap $e$ by the upward rounding of $(7c_H+8d_H)/15$.

The first table covers eleven full charts. Chart 10 is checked separately below. Together these regions include every admissible tail.

| Chart | $q$ | $s$ | Nonempty visits | Max depth | Direct | Exchange |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 2,575 | 15 | 0 | 1,288 |
| 1 | 0 | 1 | 2,414,975 | 27 | 83,548 | 1,123,940 |
| 2 | 0 | 2 | 9,456,455 | 31 | 492,430 | 4,232,949 |
| 3 | 1 | 0 | 72,091 | 22 | 0 | 36,046 |
| 4 | 1 | 1 | 7,930,035 | 27 | 353,898 | 3,611,120 |
| 5 | 1 | 2 | 10,860,801 | 29 | 807,288 | 4,623,113 |
| 6 | 2 | 0 | 9,799,559 | 31 | 143,537 | 4,756,243 |
| 7 | 2 | 1 | 84,182,725 | 32 | 6,539,285 | 35,552,078 |
| 8 | 2 | 2 | 42,240,575 | 30 | 5,530,821 | 15,589,467 |
| 9 | 3 | 0 | 76,005,571 | 31 | 917,999 | 37,084,787 |
| 11 | 3 | 2 | 32,584,903 | 28 | 3,839,405 | 12,453,047 |

For the eleven charts above, the [traversals](verify.cpp) visited 275,550,265 nonempty boxes. Of the accepted leaves, 18,708,211 used direct bounds and 119,064,078 used exchanges. Integer scale is $2^{24}$ for the exchange and $2^{26}$ by exact lift for direct tests. Round $2/3$ down. Every box first intersects with the applicable weak inequalities. Try the through-four secant, then direct bounds from depth 25. On failure split a longest weighted side in $(x,r,w,c,d,e,t)$ with weights $(4,4,3,2,1,1,1)$ and shared midpoint, starting at depth zero. Overflow trapping is enabled. Reaching a guard causes failure.

## Chart 10

Here $3/4\le c\le1$ and $e\le c\le d$. The first split is at $r=3/4$, because the weighted width of $r$ is 2 and that of $x$ is just over $4/3$. The other widths are at most one. In the upper child, $x$ has the unique largest weighted width. Its split is at $m=13981013/2^{24}$, the fixed-point midpoint rounded down. Tail contractions change neither split.

The original left-first traversal reached visit 88,000,000 at depth 27 with the lower endpoints of $x,r$ rounded down to hundredths equal to $0.88,0.77$. Thus both the entire first half $r\le3/4$ and the next subtree $r\ge3/4,\ x\le m$ had already passed. No failed test can skip a child. The checker aborts if a guard is reached. The 90,000,001st visit reached the visit guard at depth 26 in the final quadrant. Its printed box was
$$
\begin{aligned}
 &[0.8333333,0.8437499]\times[0.796875,0.8125]\times[0.921875,0.9375]\\
 &\times[0.8125,0.84375]\times[0.953125,1]\times[0.375,0.4375]\times[0.5,0.5625].
\end{aligned}
$$
The interrupted traversal supplies no conclusion for that quadrant.

Recheck the **entire** region $x\ge m,\ r\ge3/4$ using the four closed slabs $[(12+i)/16,(13+i)/16]$ for $r$, with $i=0,1,2,3$. Each starts at depth two with its own guard.

| Replay piece | $i$ | Nonempty visits | Max depth | Direct | Exchange |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 4,598,153 | 28 | 36,313 | 2,262,764 |
| 3 | 1 | 5,385,505 | 29 | 20,642 | 2,672,111 |
| 4 | 2 | 6,611,819 | 29 | 13,298 | 3,292,612 |
| 5 | 3 | 8,733,077 | 29 | 9,717 | 4,356,822 |

The [replay](verify.cpp) evaluates all six completed parts independently. Pieces 0 and 1 are the first two completed subtrees. Visits in this chart are excluded from the preceding eleven-chart total.

**Limit of extension.** An exploratory attempt with $3/4\le w,c\le1$ and $e\le d\le c$ also reached its 90,000,001st visit, at depth 24 with the following box in the stated coordinate order, rounded as printed.
$$
\begin{aligned}
 &[0.8124999,0.8333333]\times[0.8125,0.84375]\times[0.75,0.78125]\\
 &\times[0.9375,0.96875]\times[0.8125,0.875]\times[0.625,0.75]^2.
\end{aligned}
$$
It used direct tests before the exchange and weights $(4,3,2,2,1,1,1)$. Its guard leaves that extension unresolved. No conclusion uses the exploratory traversal.

## Reproduction and limits

Run `sh n7/seven_thirdinc/run.sh` at the repository root. Append a chart number from 0 through 11 to run it separately. For chart 10, an additional digit 0 through 5 selects a single piece. The [exact diagnostics](check.py) test 864 raw bounds over 432 rational profiles and enclosing boxes, including opening ties approached from below, exact copying and near-spacing thresholds. Run `python3 -B n7/seven_thirdinc/identities.py` with SymPy to check 16 symbolic identities. These diagnostics are separate from the interval proof.

The opening exchange alone can fail outside the region. At $(670,340,1000,656,512,999,767)/100000$, all seven voters use information, but switching the opening pair loses more than $4\cdot10^{-8}$. The order $2456310$ in zero-based ranks beats the original by more than $4\cdot10^{-4}$. See [three rational obstructions](obstructions.py).
