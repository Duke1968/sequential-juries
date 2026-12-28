# Increasing the three high voters before a strongest fourth

Let \(M=a_7,\ t=M^2\), and use units of \(M\). Suppose
\[
 \pi=(x,y,z,1,c,d,e),\qquad 1/2<\min(x,z)<\max(x,z)<y<1,\quad
 0<e<\min(c,d)<\max(c,d)\le1/2 .
\]
**Claim.** This order is strictly suboptimal. In particular neither \(3546\) nor \(4536\) can maximize with ending \(210\) or \(120\). This leaves \(3456\) within those six words.

By the [ratio theorem](../positions/threshold.md), assume \(y>8/13\). Write
\[
 D_T(v,h)=2+Tv(h-v),\qquad K_T(v,h)=(h+v)/D_T(v,h),
 \qquad P_T(v,h)=(h+v)D_T(v,h)/(4h).
\]
Split at \(z=K_t(x/2,y)\), the larger input to the third ballot. Both comparisons include equality.

## Third ballot active on agreement

Compare \(\pi\) to \((x,z,y,1,c,d,e)\), leaving the entire suffix fixed. Use \(y\) as unit for votes two and three, with \(j=x/(2y),\ r=z/y,\ T=ty^2,\ \delta=1-r\). Write a dot for new minus old divided by \(\delta\). The first three votes use active formulas in both orders, including the limit at equality.

Use score \(2(\rho-1/2)/M\). The [biased-prior moment inequality](../six_midcopy/active.md#1-the-first-four-votes) lower-bounds the score increase through four divided by \(\delta\) by
\[
 \frac{y^2(1+r)}{32}\left(1-\frac T4[2-T+(10-4T)j^2]\right).
\]
Indeed the strongest voter's expected output magnitude at input \(v\) in units of \(M\) is \((1+v^2)/2\). The [polynomial replay](../six_midcopy/pair.py) checks 2,250 positive coefficients.

Apply the [two-ballot secants](../six_midcopy/active.md#2-propagating-the-exchange-through-the-last-two-gains). For signs \(s,i=\pm1\), with \(+1\) denoting confirmation of the current favorite, let \(V=K_T(sj,1),\ U=K_T(sj,r)\). The magnitudes after three are \(yK_T(iV,r), yK_T(iU,1)\). With old and new second-sign probabilities \(A,B\) and conditional third-sign probabilities \(p,q\), intersect both product rules \(\dot A p+B\dot p=\dot A q+A\dot p\). The path mass divided by magnitude is respectively
\[
 \frac{A D_T(iV,r)^2}{4ry},\qquad
 \frac{B D_T(iU,1)^2}{4y},
\]
by cancellation, also giving valid bounds at null histories. The favorite's lead after three equals \(1\) if \(s=-1\), otherwise \(1+2i\).

Continue each path with the [weighted recursion](../seven_first/paths.md) at vote four. Its copying correction is zero since the fourth voter is strongest. Include only gains at five through seven in addition to the through-four bound.

## Third ballot copies on agreement

Use \((\min(x,z),\max(x,z),y,1,\max(c,d),\min(c,d))\) through six. Completing with \(e\) cannot decrease correctness. Reversing just positions two and three can lose here. At chronological abilities \((98,99,51,100,34,32,18)/10000\), the original order beats that reversal with seven informative voters, but loses to the proposed six-voter prefix by [exact likelihood](check.py).

Use the [direct and centered comparisons](../u7xy/README.md#centered-comparison) with \(W=\min(c,d)\) in place of the incumbent's seventh ability. The derivative in \(W\) sums the two old contributions. For the decreasing tail with \(W_L<1/32\), the centered test uses the same fixed upper replacement as in the cited comparison. The second ballot is active throughout. The third-vote recursion covers both sides of its threshold, including a center outside the copying region.

## Integer replay

* [Active](active.cpp). Use \(j\in[1/4,1/2]\), the four eighths of \(y\in[1/2,1]\) intersected with \(y\ge8/13\), \(r\in[1/2,1]\), \(c,d,e\in[0,1/2]\), \(t\in[0,1]\). Propagate \(jy\ge1/4,\ ry\ge1/2,\ r\ge K_T(j,1),\ e\le\min(c,d)\). Use weights \((5,6,4,4,3,1,2)\), grid \(2^{-24}\). The four panels used 41,802 visits and 20,903 accepted leaves, depth at most 20.
* [Copy](copy.cpp). Mode \(2[x>z]+[c<d]\) orders the high triple and the remaining pair. Intersect the corresponding half-intervals with \(y\ge8/13,\ z\le K_t(x/2,y)\). From depth five use the centered test unless \(c<d\) and \(d_L<1/1024\). Split on a largest positive derivative penalty when available, otherwise on a longest side in \((x,y,z,t,c,d)\) weighted by \((5,6,7,2,5,4)\). The grid is \(2^{-26}\). The four panels used 128,404 visits, 8,886 direct and 54,860 centered leaves, depth at most 25.

Both use shared endpoints, outward rounding and signed overflow traps. Unresolved guards abort. Run `sh n7/v3front/run.sh` with SymPy available. Independent likelihood diagnostics checked 544 divided lower bounds and 136 copying comparisons, including 80 shared thresholds.
