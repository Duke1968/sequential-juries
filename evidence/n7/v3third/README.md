# Increasing opening with three high voters around the strongest

**Theorem.** Divide abilities by $M=a_7$. Suppose the order is
$$
 (x,y,1,w,c,d,e),\qquad 1/2\le y<x,\quad w\ge1/2,
 \qquad 0<c,d,e\le1/2,\quad e\le d.
$$
Exchanging $x,y$ strictly raises correctness. This is a computer-assisted
theorem. It does not require a lower bound on $a_6/M$, the spacing test,
or informativeness of the three suffix ballots.

**Rank consequence.** When exactly three abilities are weak and the last
three are weak, a maximizing order with strongest third must have $x<y$.
For $d<e$ first apply [last-pair sorting](../suffix/README.md), which
cannot hurt the incumbent. In zero-based ranks the remaining prefixes are
$3465,3564,4563$. For each, all of $210,120,021$ are included in the
comparison. Thus 9 of 18 representatives remain. A stronger requirement
$x<w$ fails at $(4,5,6,1076,1077,1088,1367)/4222$ with unique optimizer
$4563210$ by the [exact scan](../core/verify.py).

The [weakest-first comparison](acb.md) then removes $021$ for all three
prefixes, leaving six representatives.

## Opening comparison

Use the [through-four test](../seven_thirdinc/secants.md) by itself.
Here $r=y/x\in[1/2,1)$, $t=M^2$, $T=tx^2$ and a dot denotes change under
opening reversal divided by $1-r$. The larger lower bound $x\ge2/3$ in
that earlier theorem is unnecessary for this estimate.

Write $u_+,u_-$ and $v_+,v_-$ for normalized magnitudes on agreement
and split in the old and new openings. Let $P,Q$ be agreement probabilities
in the new and old orders. In units of $x$ these are the
[ordinary opening secants](../six_front/README.md#1-opening-secants)
at scale $T$. Let $H$ be the [moment function](../moment/README.md)
for the strongest vote, mapping a squared input to the expected squared
output. Put $s=H'(u_+^2)$ and $f=H'(u_-^2)$. The strongest is active,
$H$ is convex, and $s\ge f$. Write $H_u=H(u^2)$. Apply supporting lines to
$$
 \frac{P(H_{v_+}-H_{u_+})+(1-Q)(H_{v_-}-H_{u_-})+
 (Q-P)(H_{v_-}-H_{u_+})}{1-r}
$$
at $u_+^2,u_-^2,u_+^2$, respectively. Use the
[opening moment inequality](../six_fourinc/moment.md) to obtain the lower bound
$$
 G=s\frac{x^2(1+r)}{16}\left(1-\frac{T(1+(1-T)r^2)}4\right)
 -(s-f)(1-Q)\dot u_-(u_-+v_-).
$$
All coefficients of the original three differences are nonnegative.
The two partial monotonicities of $H'$ used for endpoint evaluation
are [explicit](../six_fourinc/README.md#opening-exchange-in-row-three).

Score by $2(\rho-1/2)/M$. Conditional on magnitude $a$ after three votes,
the expected magnitude after $w$ is
$$
 (w^2+a^2-(a-w)_+^2)/(2w).
$$
Start with $G/(2w)$, then subtract the divided difference of the expected
copying correction $(a-w)_+^2/(2w)$. Add all remaining live gains
$(h-a)_+^2/(2h)$ at current magnitude $a$ and ability $h$, with the
[weighted path recursion](../seven_first/paths.md) starting at vote four.
In particular the ratio of path mass to magnitude after vote three
is bounded by $A D(j u_i,1)^2/4$ from incoming mass $A$, including
the continuous limit on a null path. The
[ratio bound](../six_front/README.md#2-propagating-weighted-secants)
persists through later ballots. Copies confirm without changing magnitude,
and quota four stops the branch. Clipped secants cover both directions
across a copying threshold. Thus every accepted box proves a strict
exchange for $r<1$.

## Replay

From the repository root run `sh n7/v3third/run.sh`, optionally followed by
two panel indices $i,j\in\{4,5,6,7\}$. The [verifier](verify.cpp) uses
closed eighths indexed by $i,j$ for $x,w$, $r\in[1/2,1]$,
$c,d,e\in[0,1/2]$, $t\in[0,1]$. Propagate $xr\ge1/2$ and $d\ge e$.
The face $r=1$ only encloses limiting divided differences. Bisect a
longest weighted side in $(x,r,w,c,d,e,t)$ with weights $(7,9,6,3,3,1,3)$.
Use shared midpoints, outward rounding at $2^{-24}$, signed overflow traps
and fatal depth, visit and subdivision guards.

Nonempty visits by panel follow. The run accepted 1,465,771 leaves in
2,931,526 visits with maximum depth 29.

| $i$ / $j$ | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|
| 4 | 553,199 | 166,805 | 56,925 | 42,565 |
| 5 | 555,617 | 187,367 | 72,659 | 50,469 |
| 6 | 423,735 | 132,571 | 61,389 | 34,519 |
| 7 | 399,305 | 117,609 | 54,869 | 21,923 |

The [diagnostic](check.py) separately checks 288 rational enclosures
against joint likelihoods including 36 exact fourth-vote thresholds.
