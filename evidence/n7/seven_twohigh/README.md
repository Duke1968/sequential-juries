# At most two abilities above half the maximum force fourth place

**Theorem.** If $2a_5\le a_7$, every optimal order puts the strongest voter fourth. The result includes the threshold and all ties. The [ten-opening theorem](top.md) also forces the second strongest third and an increasing opening pair, leaving at most [20 scores](../suffix_half/README.md).

**Reduction.** Use $M=a_7$, $t=M^2$ and divide all abilities and posterior magnitudes by $M$. At $a_7/a_6\ge3/2$ the claim follows from the [ratio comparison](../third_halves/README.md). Otherwise the [position theorem](../positions/README.md) leaves third and fourth. Suppose $(x,y,1,w,c,d,e)$ is optimal. By the [fourth-voter bound](../seven_thirdlow/README.md), $w>1/2$. Thus $w=a_6/M>2/3$ and $x,y,c,d,e\le1/2$. All seven voters must be informative. Indeed the first four use their signals on some histories, and deleting any later copier would force $y>2/3$ by the [six-vote comparison](../six_wtail/README.md). Therefore $d>e$, and $15e<7c+8d$ if $c<e<d$, by the [suffix tests](../suffix_all/README.md).

Let $a$ be the magnitude after the first two votes and $m$ the vote lead of the posterior favorite. Using $K(v,h)=(h+v)/(2+tv(h-v))$ on active votes,
$$
 (m,a)=(0,K(-x/2,y))\quad\text{or}\quad(2,K(x/2,y)).
$$
On a split $a\le y/2\le1/4$. On agreement $a\le (x/2+y)/2\le3/8$.

## Exchange and the exceptional band

Consider the fixed order $(x,y,w,1,c,d,e)$. The [secant comparison](exchange.md) proves a strict conditional improvement whenever the following input bounds hold.

| $m$ | Maximum $a$ | Minimum $w$ | Visits | Depth |
|---:|---:|---:|---:|---:|
| 0 | $1/4$ | $2/3$ | 7,474,573 | 37 |
| 2 | $21/64$ | $2/3$ | 331,795 | 27 |
| 2 | $3/8$ | $11/16$ | 834,291 | 29 |

Consequently the same exchange wins on both outcomes unless $w<11/16$ and the agreement magnitude exceeds $21/64$. The latter is a restriction on the abilities computable before voting.

In this remaining band [direct comparison](band.cpp) instead beats the **unconditional** incumbent with one of the fixed prefixes $3456,345621,245631,235641$ (zero-based ranks). Start with $2/3\le w\le11/16$, $x,y,c,d,e\in[0,1/2]$ and $t\in[0,1]$. Intersect with the suffix conditions above and $x/2+y\ge21/32$, dropping boxes whose agreement magnitude cannot reach $21/64$. Use weak closures and outward rounding.

Raising $e$ to $\min(e_U,d)$ cannot hurt the incumbent because it acts last. Use the [unrestricted upper score less lost gains](../seven_deep/README.md), with the lower endpoint $\min(e_U,d_L)$ for the raised voter. Bound the rival prefixes by the [stopped-score recursion](../six_positions/bounds.md) using the original order statistics. A strict separation ends a branch. Otherwise bisect a longest weighted side in $(x,y,w,c,d,e,t)$ with weights $(4,5,6,4,3,2,1)$. The scale is $2^{26}$. The band took 54,543 visits and 27,272 accepted leaves, maximum depth 22.

The two arguments cover every profile in the theorem. Neither chooses a voting order in response to ballots. The proof uses integer interval and earlier polynomial certificates. Run `sh n7/seven_twohigh/run.sh` at the project root. The [independent checks](check.py) use exact conditional likelihoods on 864 enclosures and 27 whole-order comparisons.
