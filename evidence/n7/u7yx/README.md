# Decreasing opening with a weak second voter

For two high opening voters see [the mixed-suffix extension](both.md).

Normalize by \(M=a_7\), and set \(t=M^2\). Consider the chronological order
\[
 (x,y,z,1,c,d,e),\qquad y\le1/2<\min(x,z,H),\qquad H=\max(c,d),\quad e<W=\min(c,d).
\]
**Claim.** If the second voter is informative, the order is strictly suboptimal. This covers both remaining suffix orientations for \(q=3,2,1\) (36, 48 and 40 words respectively) subject to informativeness. When \(y\le x/2\), use the [copier reduction](../six_positions/seven.md) instead.

## Comparisons

Write \(u<v<w\) for the rearrangement of \(x,z,H\). The [ratio theorem](../positions/threshold.md) requires \(w>8/13\) at a decreasing-opening optimum. The first test reverses \(x,y\) using the [weighted exchange](../seven_fourinc/exchange.md) with the actual suffix, including \(e\). Convert intervals into \((x,y/x,z,c,d,e,t)\), intersecting \(y/x\) with \([1/2,1]\) and rounding outward from grid \(2^{-26}\) to \(2^{-24}\).

For the other tests compare two rival prefixes, each completable with \(e\).
\[
 (y,\min(x,z),\max(x,z),1,H,W),\qquad
 (u,v,w,1,f,g).
\]
Set \((f,g)=(y,W)\) for \(W\le1/2\), and \((W,y)\) for \(W>1/2\).
The [direct bound](../u3weak/README.md#main-comparison) uses through-four or through-six values. The [centered difference](../u7xy/README.md#centered-comparison) raises the incumbent's last ability to \(W\), combines both old \(W\) derivatives, and matches the rival derivatives by voter. The low-\(W\) adjustment for decreasing tails is unchanged. Use the centered test only when \(2p_y\ge p_x\) at the rounded midpoint. This linear constraint persists along the whole segment to a feasible point, so the second observation is active up to boundary equality.

## Coverage

Mode \(4j+2[x>z]+[c<d]\) uses \(j=0,1,2\) when \(H\) is largest, intermediate or smallest among \(x,z,H\). Initialize the high coordinates in \([1/2,1]\), the weak ones in \([0,1/2]\), and \(t\) in \([0,1]\). In the high extension \(W\ge1/2\) and \(e\in[0,W]\). Apply the order constraints, \(w\ge8/13\), \(2y\ge x\). From depth six allow centered tests. Split on the largest positive centered penalty when available, otherwise on a longest side in \((x,y,z,t,c,d,e)\) weighted by \((6,8,5,2,4,4,1)\). Closed children share the midpoint. Use signed overflow traps and fail explicitly at resource limits.

| Remaining pair | Visits | Reversal | Centered | Direct | Depth |
|---|---:|---:|---:|---:|---:|
| [Mixed](verify.cpp) | 3,388,306 | 656,156 | 1,035,822 | 2,181 | 30 |
| [Both high](high.cpp) | 2,068,992 | 161,027 | 866,524 | 6,951 | 30 |

Run `sh n7/u7yx/run.sh` and `sh n7/u7yx/run.sh high` at the root. Append mode numbers for individual checks. Each driver also tests 360 rational boxes and 1,080 secants against [independent likelihood values](check.py), including the second-vote copying threshold. The diagnostics do not establish coverage.
