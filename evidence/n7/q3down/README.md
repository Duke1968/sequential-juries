# First–sixth exchange above a quarter

Work in strongest-voter units \(M=a_7\), with \(t=M^2\).
For \(q=3\), consider
\[
 (x,y,H,1,c,d,e),\quad
 0<x,e<d,\quad 1/4\le d\le1/2,\quad
 1/2<y,c<H<1,\quad H\ge8/13.
\]
The order is strictly suboptimal. The [lower band](../v3six/README.md)
then gives the same conclusion for all \(0<d\le 1/2\). The four
words are \(0356421,0456321,1356420,1456320\). Both orders of \(x,e\)
are allowed, as are both orders of \(y,c\).
In each word \(H=a_6/M\). For \(H\le 8/13\) the
[four-order theorem](../four_close/README.md) excludes these openings.
Thus the exclusion holds throughout \(q=3\) without an informativeness
assumption.

Use the [same two comparisons](../v3six/README.md). Either exchange
\(x,d\), keeping \(e\) last, or compare to a prefix
\((y,c,H,1,d,x)\) or \((c,y,H,1,d,x)\) through six, followed by \(e\).
Their admissibility and all update formulas are unchanged.
The [curvature proof](../v3six/curvature.cpp) applies on the upper band,
since \(d\le1/2\) keeps the input at vote three below \(K(1/4,H)\).
The final two gain estimates require only \(td^2\le1/4\), as in the
[weak-voter exchange](../r4first/descending.md). In particular, the
probability secant is monotone in the auxiliary slope when the sixth
sign is negative. Indeed \(td^2 w(z+Xw)\le1/2\) and
\(2+td^2(1-z^2)\ge2\), in the notation of
[the final pair](../first_d_below/README.md#2-the-final-pair).

## A quantitative moment inequality

Write \(L_h(V)\) for the normalized conditional second moment
at squared input \(V\) and ability \(h\), and put
\(m_h(v)=L_h'(v^2)\), \(\alpha_h=m_h(0)\). In
[physical units](../moment/README.md#1-one-observation)
\(L_h(V)=h_{th^2}(tV)/t\).
On the active region, with \(T=tV\) and \(k=(th^2-T)/(1-T)\in[0,1]\),
\[
 L_h''(V)=\frac{2t[k^3+16-8k+4T(1-k)]}{(4-kT)^3}
 \ \ge\ \frac{9t}{32}.
\]
Indeed \(k^3+16-8k\) decreases to 9 and \(4-kT\le4\).
Integration yields \(m_h(v)\ge\alpha_h+9tv^2/32\).
Use the active one-sided derivative at equality and the continuous
limit at \(t=0\).

Use the notation of the lower band and replace its even convex
function \(B\) by
\[
 B_*(v)=B(v)+L_H(v^2)-\alpha_H v^2.
\]
The added residual is increasing convex in \(v^2\), so its composition
with squaring is even convex. The expected score through five before
the unanimity correction is exactly
\[
 1+\mathbb E\left[(\alpha_H-\lambda/2)v^2+B_*(v)\right].
\]
Apply the [same two tangents](../first_d_below/README.md#a-quantitative-tangent-bound)
to \(B_*\). At both tangency points
\(0\le v\le K(1/4,H)<H\), hence
\[
 B_*'(v)\ \ge\ B'(v)+9tv^3/16.
\]
This is `qderiv`. For the leading term, `qslope` takes the larger of
the original lower bound for \(m_h(v)\) and the new one, evaluating
\(\alpha_h=(3-th^2+t^2h^4/4)/4\) at the upper endpoint of \(th^2\) by
monotonicity.

## Signed correction and last ballots

With \(p,p',k,k',U,U'\) as in the
[unanimity correction](../v3six/README.md#exchange-through-five),
when \(k'<c\) throughout the box, retain the signed secant
\[
 \frac{\dot p(U')^2-p(U+U')\dot k}{cd}
 = \frac{\dot p U^2-p'(U+U')\dot k}{cd}.
\]
A negative value lowers the total loss charged. At a possible switch
use the existing nonnegative bound.

For each live path after five, compute old and new magnitudes \(r,s\)
directly in \(M\) units and use \(z=r/d,\ w=\min(1,s/x)\) in the
terminal calculation. Intersect \(m=p_5/d\) on dissent with
\[
 \frac{p_4 z D(-k,c)^2}{4c},
\]
which follows by eliminating \(r=K(-k,c)\).
Intersect \(m_1=m-(1-X)f\) with \(p'_5/d\) evaluated independently.
All clipping and the allowance for negative sixth-output rates remain
as in the lower band. The direct alternative uses the same
[centered comparison](../u7xy/README.md), raising \(e\) to \(d\) in the
incumbent. The replacement for small \(d\) never applies.


## Coverage and verification

Run `sh n7/q3down/run.sh` from the repository root. An optional
argument \(i\in\{4,5,6,7\}\) selects a single closed slab
\(i\le16d\le i+1\). This replays the lower band's curvature check,
the [rational diagnostics](check.py) and the [upper-band traversal](verify.cpp).
The original [lower-band traversal](../v3six/run.sh) is separate.

Use the same outward \(2^{-24}\) grid, exact conversion to \(2^{-26}\)
for centering and signed overflow traps. On each slab set \(X,t\in[0,1]\),
\(y,c\in[1/2,1]\), \(H\in[8/13,1]\), and propagate \(y,c\le H\).
Test exchange first, then also centering from depth eight. Bisect
a longest weighted side of \((X,y,c,d,t,H)\) with weights
\((2,4,8,5,3,4)\), retaining the shared endpoint. Unresolved bounds
abort at 20 million visits or depth 72. The proof uses interval
subdivision and the analytic inequalities above.

| \(i\) | Visits | Exchange leaves | Direct leaves | Maximum depth |
| --- | ---: | ---: | ---: | ---: |
| 4 | 877,785 | 306,364 | 132,529 | 30 |
| 5 | 2,145,621 | 780,625 | 292,186 | 33 |
| 6 | 2,989,399 | 1,073,724 | 420,976 | 32 |
| 7 | 2,761,263 | 1,083,484 | 297,148 | 31 |
| Total | 8,774,068 | 3,244,197 | 1,142,839 | 33 |

The curvature replay passed in 1,553,427 visits. The separate likelihood
audit checked 476 exchanges and four direct comparisons, including 401
fully informative profiles and 67 exact thresholds for the hypothetical
unanimous fifth vote. It also checked 1,440 lower slope bounds against
rational forward secants of the convex functions. These are diagnostics.

The exchange alone can lose. For each \(D\in\{250,255,264,275\}\)
consider the chronological physical abilities
\[
 (18,554,990,1000,970,D,D-6)/1005 .
\]
At all four profiles the audit verifies a strict exchange loss and a
strict win by the direct comparison.
