# Opening restriction when the strongest votes third

**Theorem.** Write any optimal order with strongest third as $(x,y,1,w,c,d,e)$ in units of $M=a_7$. Then
$$
 y>1/3\quad\text{or}\quad x+2y>1.
$$
In particular $\max(x,y)>1/3$, $y>1/4$, and a counterexample to the eight orders with $y\le1/3$ and strongest third would require a decreasing opening, since $x>1-2y\ge y$.

**Proof.** The [fourth-voter theorem](../seven_thirdlow/copier.md) gives $w>1/2$ and the first four are informative. Thus $2y>x$, proving the $1/4$ consequence once the theorem holds. If a later voter copies throughout, deletion gives a maximizing six-list, hence $y>2/3$ by [the six-list comparison](../six_wtail/README.md).

Suppose all seven are informative with $y\le1/3$ and $x+2y\le1$. Then $x<1/2$. Also $d>e$ and $15e\le7c+8d$ by [suffix necessity](../suffix_all/README.md). Two restrictions follow.

* $\max(c,d)>1/2$ since [at most two high abilities](../seven_twohigh/README.md) would force the strongest fourth.
* $\max(w,c,d)>2/3$ by [the ratio comparison](../third_halves/README.md).

## Exchange

Put $t=M^2$. After an opening split and agreement the respective posterior magnitudes are
$$
 \frac{y-x/2}{2-t(x/2)(y+x/2)}\le\frac y2\le\frac16,\qquad
 \frac{y+x/2}{2+t(x/2)(y-x/2)}\le\frac14.
$$
The first inequality uses $ty(y+x/2)<2$. If $w\ge7/8$ and $\max(c,d)\le5/8$, swap the third and fourth voters. Apply the [conditional secant comparison](../seven_twohigh/exchange.md) on these two ranges. Both voters use their signals in either order since the incoming magnitude at fourth is at most $(1+1/4)/2<7/8$. The continuation recursions accept arbitrary $c,d,e\le1$ subject to $d\ge e$ and the spacing inequality. We enlarge their test range to $[0,5/8]$ for these three coordinates. The [exchange verifier](exchange.cpp) gives strictly positive improvement conditional on either opening outcome.

| Opening | Visits | Maximum depth |
|---|---:|---:|
| Split | 12,695,544 | 35 |
| Agreement | 204,102 | 25 |

## Remaining boxes

Use $(x,y,w,c,d,e,t)$ with $S=2^{26}$. The [direct verifier](verify.cpp) starts with upper endpoints $1/2,\lceil S/3\rceil/S,1,1,1,1,1$ and zero lower endpoints except $w\ge1/2$. Intersect with the opening and suffix restrictions using outward rounding. If two upper endpoints among $w,c,d$ are at most $\lfloor 2S/3\rfloor/S$, raise the other lower endpoint to this value. Enforce $\max(c,d)>1/2$ by discarding impossible boxes or raising the only possible high voter to $1/2$. Outside the exchange region $w<7/8$ or $\max(c,d)>5/8$. Propagate these bounds in the same manner.

For $(\rho-1/2)/M$, use [the unstopped upper bound minus the first-decision loss](../seven_deep/README.md) with sequence $y,1,w,c,d,e$ after $x$. For the incumbent only, raise $e$ to $\min(e_H,d)$ by monotonicity of the last gain $(e-v)_+^2/(4e)$ at magnitude $v$. Sort the original endpoints separately. Use [lower bounds](../six_positions/bounds.md) for fixed prefixes $3456,345621,245631,235641,346521$ (zero-based ranks). Future gains are nonnegative. Strict superiority of any one suffices and the comparison is unconditional.

Bisect the largest weighted width with weights $(1,2,10,6,4,1,1)$, sharing endpoints. The direct traversal took 20,455,361 visits with 10,227,681 accepted boxes and maximum depth 42. Empty children are omitted.

Run `sh n7/third_pair/run.sh` from the project root. Both comparisons use integer interval arithmetic with signed overflow traps. The [rational diagnostics](check.py) test every excluded word on 54 complete scans independently of the interval proof.
