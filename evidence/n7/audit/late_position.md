# Late-position dynamic programs

For [six_all](../six_all/certificate.md#L11), temporary rank 5 still denotes $a_7$, and $p\le5/6$ means $C=a_7/a_6\ge6/5$. Use the deferred seven-voter optimum. [Last-pair sorting](suffix_all.md) reduces seventh to sixth and sorts the tail after fifth. See [early exclusions](../early_lower/sixths.md).

| Strongest | [late_dp](../late_dp/verify.cpp#L52) | [late_close](../late_close/verify.cpp#L196) | [late_lower](../late_lower/README.md#L9) |
|---|---|---|---|
| Fifth | $C\ge3/2$ | $[5/4,3/2]$ | $[6/5,5/4]$ |
| Sixth | $C\ge7/5$ | $[5/4,7/5]$ | $[6/5,5/4]$ |

* Subtract squared bias from conditional $W$. Stopping gives $-(C-v)^2$, copying preserves bias and adds one to the margin. Active ballots add the moment increment and send $h\to1\pm h$. The strongest leaves only future gains. [Moment convexity](../moment/README.md#L25) gives slope $\beta$ at worst. $F_0\le13/8$, $F_2$ decreases above $2/5$ by logarithmic differentiation.
* **Caps.** In $(w,W]$, charge the smallest cap strictly above $w$, freeing the larger cap. Copies cost nothing. Reachable children pass popcount.
* [Closer ratios](../late_close/verify.cpp#L45). By [last-pair monotonicity](last_pair.md), raise abilities and lower magnitude. Move prior first at true $tC^2\le1$, then ability and scale. The [unstopped benchmark](../late_close/verify.cpp#L171) uses fixed-mean contraction and subtracts unanimity at original parameters.
* [Lower fifth](../late_lower/fifth.cpp#L97). The $11/16$ split covers equality. The four-cap test follows high-regime success. Nine live branches retained.
* At $S=2^{20}$ all bias-grid squares are exact. Reciprocals round outward. With $C$ replaced by its cutoff or bounded by $3/2$, each weight is below $7S$, unweighted gains below $S$ and at most five increments below $S$ each. Products fit $2^{50}$. Strict tests trap overflow.

`.venv/bin/python3 -B n7/audit/late_position.py` checks [22 identities and 22,640 cap transitions](late_position.py). Replays separate.
