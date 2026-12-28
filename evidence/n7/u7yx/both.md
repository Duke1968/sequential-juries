# Decreasing high openers and one high suffix voter

**Claim.** In units of \(M=a_7\), an order
\[
 (x,y,z,1,c,d,e),\quad x>y>1/2,\quad z>1/2,\quad \max(c,d)>1/2\ge\min(c,d)>e
\]
is strictly suboptimal. This covers 24 decreasing-opening words when exactly two abilities are weak.

**Proof.** Apply the [decreasing-opening comparisons](README.md), using the mixed remaining pair and the same two rival prefixes. The [driver](both.cpp) starts \(x,y,z,H\) in \([1/2,1]\) and propagates \(y\le x\). Because \(2y\ge x\), the second ballot is active up to boundary equality. In the opening reversal the third vote may copy after agreement. The [exchange bound](../seven_fourinc/exchange.md) accommodates that case via the extension of the moment map by the identity. The [centered test](../u7xy/README.md#accounting-for-third-vote-copying) clips at that threshold and takes the hull across the join.

The twelve modes and interval weights are unchanged. The integer traversal took 8,540,578 visits, with 3,097,801 reversals, 1,171,902 centered leaves and 592 direct leaves. Maximum depth was 31.

Replay with `sh n7/u7yx/run.sh both`. The independent diagnostics check 360 likelihood boxes and 1,080 secants, including third-vote copying thresholds.
