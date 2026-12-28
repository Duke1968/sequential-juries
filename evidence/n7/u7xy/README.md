# Two high openers followed by a weak third voter

The [two-high extension](high.md) handles both remaining suffix orientations when at most two voters are weak.

**Claim.** Normalize by \(M=a_7\), put \(t=M^2\), and let exactly three abilities be at most \(1/2\). A maximizing order with an informative third voter cannot have the form
\[
 (x,y,z,1,c,d,e),\qquad x,y>1/2\ge z,\qquad
 H=\max(c,d)>1/2\ge W=\min(c,d)>e .
\]
This covers both possible positions of the strongest remaining voter after [suffix reduction](../q4credit/README.md).

If vote three copies everywhere, use the [six-voter representative theorem](../six_positions/seven.md) to retain an optimal candidate. This comparison makes no strictness assertion about such orders.

## Comparison

Assume \(\max(x,y,H)>8/13\) by the [ratio theorem](../positions/threshold.md). Vote three requires \(z>K(-x/2,y)\) for activity on the opening split, the smaller input. Raise the final ability to \(W\) on the incumbent side using [last-voter monotonicity](../sorted_three/pair.md). Write \(u<v<w\) for the rearrangement of \(x,y,H\). Compare to the two six-voter prefixes
\[
 (z,\min(x,y),\max(x,y),1,H,W),\qquad (u,v,w,1,z,W).
\]
Completing each with the original \(e\) cannot decrease correctness. 

Use the [direct bound](../u3weak/README.md#main-comparison) and a centered difference of actual scores. The direct bound raises all three suffix abilities to their upper endpoints for \(c>d\), only the last pair otherwise.

### Accounting for third-vote copying

Work in units \(4(\rho-1/2)/M\). With strongest fourth, the score through four is one plus the expected squared magnitude after three. Write the latter as the opening term \(x^2/4\) plus expected conditional increments at votes two and three, using the corresponding opening ability on a rival. Both second votes are active. The third vote may copy, including after an agreement.

At magnitude \(v<s\) and current ability \(s\) put
\[
 V=v^2,\quad T=tV,\quad H_0=s^2-V,\quad r=tH_0/(1-T),\quad D=4-rT .
\]
The [moment identity](../u3weak/README.md#a-polynomial-bound-through-four) gives increment \(J=H_0(1-T)/D\). Direct differentiation yields
\[
 J_s=8s(1-T)/D^2,\qquad
 J_v=2v(1-T)\left[r(r-T)/D^2-(1+r)/D\right],\qquad
 J_t=-2H_0 V(2-r)/D^2 .
\]
Clip \(H_0\ge0\) and \(r\le1\) by activity and \(ts^2\le1\). Add the expected child values and differentiate as in the [tail recursion](../u3weak/README.md#remaining-gains-and-clipping), calling that recursion directly after three votes. On copying, take only the confirming continuation without changing magnitude. At a crossing, intersect with each closed branch and take the hull. The two value formulas agree at equality, so these derivative bounds integrate along segments even across thresholds.

### Centered comparison

Compute the difference \(F\) of a rival and the raised incumbent in coordinates \(a=(x,y,z,t,c,d)\), matching derivatives by voter and scale. The old derivative in \(W\) sums contributions from both final occurrences. For a decreasing tail with \(W_L<1/32\), instead fix both old weak abilities at \(\max(W_U,1/32)\) by [monotonicity](../sorted_three/README.md), giving zero old derivative. The rivals always use the original \(W\).

With \(p\) the midpoint rounded down and \(B\) the box, require
\[
 \underline F(p)+\sum_i\inf\left([\partial_i F](B)(B_i-p_i)\right)>0 .
\]
The order constraints among the three high abilities survive midpoint rounding and interpolation. Interpolation can cross the threshold for \(z\) since the recursion covers both branches.

## Coverage

The [verifier](verify.cpp) uses mode \(4j+2[x>y]+[c<d]\), with \(j=0,1,2\) when \(H\) ranks largest, intermediate or smallest among \(x,y,H\). Initially \(x,y,H\in[1/2,1]\), \(z,W\in[0,1/2]\), \(t\in[0,1]\). Propagate order, the lower bound on \(w\), and the split constraint on \(z\). The seventh slot in the box is an unused zero.

Apply the direct test first. From depth seven with \(z_L\ge1/1024\) also try centered bounds. Bisect on a largest positive derivative penalty when available, otherwise on a longest weighted side with weights \(6,7,6,2,5,5\). Children share their endpoint. Use outward rounding on the \(2^{-26}\) grid with signed overflow traps. Unresolved resource limits abort.

Run `sh n7/u7xy/run.sh` from the root, optionally appending a list of mode numbers. All twelve modes passed in 2,740,538 visits, with 1,365,521 centered and 3,391 direct leaves and maximum depth 28. The [independent probe](check.py) checks 360 rational boxes against exact joint likelihoods, including 1,080 directional secants. These tests are diagnostics.
