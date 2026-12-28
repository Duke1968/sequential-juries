# Prefix-preserving suffix comparisons at three ratios

**Finding.** All three reductions to \(cba,bca\) are valid, conditional on their stated interval inequalities. No strictness is needed from sorting unless the fifth voter actually observes. The close-ratio proof needs the final-copy correction. The separate small-opening exclusions support first_d_close.

| Reference | Ratio \(g=a_7/a_6\) | Fixed first four in physical units |
|---|---|---|
| [B](../suffix_below/README.md) | \(g\ge15/8\) | any three, then \(a_7\) |
| [O](../suffix_ordered/README.md) | \(g\ge7/4\) | either order of two, then \(a_6,a_7\) |
| [L](../suffix_close/README.md) | \(13/8\le g\le7/4\) | \(X<Y<a_6,\ Y\ge15a_6/32\), then \(a_6,a_7\) |

The local dependency is [conditional sorting and two-confirmation masses](../suffix/README.md) lines 24–36, 78–115. The [thirdlast](../thirdlast/README.md) formulas at 74–84, 90–112, 136–149 are rederived below. No earlier two-suffix theorem is assumed. The additional [small checks](../suffix_close/small.md) depend on [opening bounds](small_caps.md), including unrestricted observation.

## Histories and mass comparisons

Normalize by largest unused ability, writing \(0<a<b<1\), \(A=a1b,\ B'=b1a,\ E=1ba\). Use the source notation \(C,t,K,P,D\), \(w=C/\gamma\) in B,O with \(\gamma=15/8,7/4\), and \(w=z,\gamma=g\) in L. For L, \(z>1\) and \(t z^2\le64/169\). All history statements require positive mass.

* Confirmation at magnitude \(u<d\) gives at most \((u+d)/2\), dissent at most \(d/2\). After two votes the agreement and split magnitudes obey \(m\le v\le3w/4,\ m\le w/2\), omitting impossible splits. In L, \(v\ge Y/(2c_0)\ge15z/64\). Magnitude before \(C\) is at most \(7w/8\), hence the strongest observes. Reflect the first vote to plus. The four-vote histories in B:13–24, O:15–24, L:15–24 are exhaustive. Besides unanimity, \(+++-,+--+,+-+-,++--\) give respectively the favored trailer \(h\) and ties \(r,R,J\). Remaining \(+---,+-++,++-+\) favor the 3–1 leader. Only the last of those three can be a dissent by \(C\), then from magnitude at most \(w/2\).
* Dissent \(K(-u,C)\) decreases in \(u\), confirmation by voter three increases in prior, including copying. Hence \(h\le r\le R\le C/2\le J\) whenever present. Dissent lower bounds for \(h,r,R\) use \((C-u)/2\) at \(u/w=7/8,3/4,1/2\). A positive split always gives \(r\). An absent split leaves at most \(J\) tied. If \(a\) copies on every tie, sorting to \(E\) suffices, strictly on any 3–1 where \(a\) observes by the adjacent-swap rule. Otherwise \(h\le l_*<a\), where \(l_*=r\) or \(J\) if no split.
* For \(s=K(u,z),d=K(-u,z)\), \(s-d\le u,\ s+d\ge z\). The first follows by clearing denominators, since the numerator of \(u-(s-d)\) is \(tu(z^2-u^2)(2-tu^2)\). In O,L, \(p_h\ge p_r\) since \(v-m\le x/2\), agreement log odds on vote two are at least \(x/y\), confirmation by \(z\) is likelier, and the log cost of dissent by \(C\) is at most \((5/2w)(7/10)(x/2)<x/y\). Here \(x,y\) are the first two normalized abilities. For \(L_1(u)=-\log P(-u,C)\), \(L_1'\) is convex increasing by the positive power series in B:41. The script checks all endpoint bounds B:42, O:37–39, L:40 at \(t=C^{-2}\). B has \(L_1'<2/w\). O uses the mean of the endpoint bounds at \(w/2,7w/8\). L uses \(w/2,3w/4\) only on the split. These secant bounds absorb the dissent-to-confirmation log ratio \(\le-2u/z\), yielding \(p_R\le p_r\) and B,O's first step for \(p_J/p_h\).
* Sharpen \(p_R/p_r\) at \(u=m\) with \(q=m/w\), \(\xi=s/w\). The three factors are bounded by \((1-q)/(1+q),1+q/(\gamma-3/4),2r/(C-s)\). In B use \(q\ge2\xi-1\ge2\gamma-4r-1\), \(C-s\ge9/8\), and the decreasing product of the first two factors. In O the product is at most \(1-q\le2(1-\xi)\). Iterating \(\xi=\gamma-2r/w+trw\xi(\gamma+\xi)\) gives O:53–64 since \(w\ge1\), and \((1-\xi)/(\gamma-\xi)\) decreases. For O,L, expand \(K(-u,C)\) through its linear term in \(t\). At \(u=s,d\), \(C^2-u^2\ge(5/2)w^2,2w^2\) respectively by regime. Thus the correction absorbs \((s+d-z)/2\) by O:73, giving \(r+R\ge5/4,9/8\).
* For B,O, \(p_J/p_h\le P(d,C)/P(-d,C)\le1+6d/(2C-3d)\) at \(u=v\), by \(4CP(d,C)=2C+d[2+t(C^2-d^2)]\). Since \(J-C/2\ge d/4\), when \(J<1\) one has \(d\le1/4,1/2\) respectively. B also uses \(J-h\ge K(d,C)-K(-d,C)\ge d/2\) and each affine branch of \(N(J)(1-J)\) decreases. In O and L, \(C/2-h\ge s/(4+2s/C)\) by maximizing \(t\). This gives \(J-h\ge w/5,3w/16\) respectively. For O, with \(j=1-J\), \(j(5/2-12j)\le25/192<1/7\), giving O:83 with the other two caps. L uses the direct probabilities below.

## Conditional estimates and aggregation

Use \(U=(V(B')-V(A))/(b-a), W=(V(E)-V(A))/(1-a)\). Set \(\lambda_l=[\theta(1-a)/(a-l)-1]_+\), with \(\theta=11/10\) in B,O and \(23/20\) in L. Use just one comparison \(U+\lambda_{l_*}W\) throughout. Its strictly positive expectation proves strict loss of \(A\) against at least one fixed order.

* On every 3–1 history \(W\ge0\). At favored-leader magnitude \(d\ge9/16\), \(A\) cannot change the verdict if \(a\le d\). Otherwise the gain of \(x1y\) over the leader equals \(P(-d,x)P(j,1)[s+g(y,s)]\), \(j=K(-d,x), s=K(j,1)\). Raise \(x\) from \(a\) to \(b\), lowering \(y\) equally. The first log slope is at least \(d/[x(x-d)]-t/(2-2t)\ge9/7-t/(2-2t)>1/2\). Both posteriors increase and the terminal log cost is at most \(1/(4s)\le1/2\). Thus \(U\ge0\).
* At copying tie \(a\le l<1\), write \(q=P(-l,1),s=K(-l,1)\). The continuation in \(B'\) after voter five is \(f(v)=v/2+P(-v,1)[j+g(a,j)]\), \(j=K(-v,1)\). Each supporting line of the bracket has slope \(m\in[0,1]\), intercept \(b_0\in[0,1/4]\), giving curvature \((m+3tv b_0)/2\ge0\) and slope at least \(v/2-(2+t)/16\). Thus \(f\) is convex on the full magnitude interval and increasing above the relevant \(l\ge9/16\). Jensen and mean absolute posterior \(\ge l\) permit a copy instead. Hence \(U\ge-q(1-s^2/(ab))/4\) for \(s<a\), and conditional sorting gives \((1-a)W\ge qP(-s,b)g(a,K(-s,b))\). At \(l\ge1\) both differences vanish.
* For \(R,J\), respectively, the caps on \(s/b\) also apply to \(s/a\). In B use \(s\le(1-l)/(2-2t)\) and \(a>9/16\). In O use the same bound with \(1-R\le\min(3/8,r-1/4)\), whose ratio to \(r\) peaks at \(5/8\). In L use \(D(-R,1)>3/2\) through \(R=3/4\), \((1-R)/r\le7/9\) by \(r+R\ge9/8,\ R\ge9/16\), then \(D>6/5\) above. For \(J\) use \(J\ge13/16\). This verifies B:77, O:99, L:71. Since \(a(b+s)\le a(2-a)\le1\), \(aD(-s,b)-b+s\ge2a-b+(1-t)s\). Use positive parts when \(2a-b<0\). The script checks the endpoints of the concave \((1-u)(1+\alpha u)^2\) for \(\alpha=.7,2/3,.6\) and the respective caps. This yields the source \(D_\eta\) discounts.
* L retains the \(s^2\) correction. With \(x=(1-R)/L_*\), \(s\ge x L_*/2\), and \(q\le(1-R)(1-7t/16)/2\), the only positive loss has factor bounded by \(x(D-v_*x^2)\). Use both \(xD\le D\) and \(x^3\ge3x-2\), giving the minimum of \(D\) and the larger endpoint \(2v_*,D-v_*\). This bound also covers a nonpositive loss.
* In B:88–104 the first informative split tie pays for a copying \(R\). The trailer pays for copying \(J\). In O:109–120 and L:105–116, the trailer additionally supplies credit \(G(h)\) to \(r\), since \(p_h\ge p_r\) and \(G\) is nonincreasing. The trailer price uses \(\lambda_h\le\lambda_{l_*}\) and \(W\ge0\). Copying discounts decrease with \(\lambda\). On informative \(R,J\) interpolate from \(U>0\) to the strictly positive comparison at \(\lambda_l\), since \(\lambda_{l_*}\le\lambda_l\). Their magnitudes exceed \(5/8\) in O and \(9/16\) in L strictly, using \(w>1\). L checks uncredited positivity separately there. When no split exists, only \(J\) can be an informative tie, already positive. No history-specific optimizer is used.

## Source audit

Sources Bv [suffix_below/verify.cpp](../suffix_below/verify.cpp), Ov [suffix_ordered/verify.cpp](../suffix_ordered/verify.cpp), Lv [suffix_close/verify.cpp](../suffix_close/verify.cpp). Lv:1–2 imports Ov with its driver disabled.

**Arithmetic.** Bv/Ov:7–60 use signed 64-bit numerators at \(S=2^{24}\). Negative-remainder correction gives floor, negating the opposite floor gives ceil. Products use monotonic endpoints for nonnegative intervals or all four corners otherwise. Division requires positive lower denominator, choosing denominator endpoints by sign. Interval squaring by multiplication may be loose across zero. Minima, maxima and positive parts are endpointwise. For capped \(n/d\) the opposite extrema are used, returning upper one if \(d_{\min}=0\). True denominators are positive on the strict domains. Every runner compiles with signed overflow traps, exits on failure, and uses floating output only in failure diagnostics. No untrapped unsigned products, shifts of negative values, division by negative integers or variable array sizes enter the bounds.

For secants, \(Z=(f_0,f_1,[f])\) with common parameter increment. Product slope is \([f]g_1+f_0[g]\), quotient slope \(([f]-(f_0/g_0)[g])/g_1\). For squared positive parts multiply by the sum of positive endpoints if both are nonnegative, otherwise enclose the multiplier between zero and that sum. These rules allow boxes crossing a knot or meeting zero increment without division by increment.

**Trailer.** Bv:63–86, Ov:99–121, Lv:7–28. Put \(d=1-h,\ x=h+dy,\ w'=h+dz\). Write \(F=D(h,x),j=K(h,x)=h+dJ,\ H=D(j,1)\). The gain over the leader is
\[
 Q(x)+P(h,x)P(j,1)g(w',K(j,1)),\qquad Q(x)=P(h,x)(1+j)^2/4.
\]
The script verifies \(Q(x)-Q(h)=d^2 yT(y)\) with the coded numerator and denominator, and \(1-K(j,1)=d(1-J)(1+tj)/H\). Thus score.s is \(U/d\) by slopes \(1,-1\) as \((y,z)\) runs from \((u,v)\) to \((v,u)\). If \(u<(1-th^2)/(2+thd)\), \(a\) copies on confirmation by one. For \(1ab\) the two-confirmation probability weakly exceeds that for \(a1b\), the bias mass is \(Q(h)\), and the posterior is no larger, so the last gain cannot be smaller. Sorting to \(E\) gives \(V(E)-V(A)\ge-d^2uT(u)\). Add \([\theta-u/(1-u)]_+[-T(u)]\) only if both strict tests hold across the box. Otherwise \(W\ge0\) suffices.

The price uses \(\lambda_h=[\theta(1-u)-u]_+/u\), \(1-a=d(1-u)\). Bv:81–85 implements \(N(p)\min(1-u,1/(16d))\). Ov:114–121 subtracts credit when possible, drops the remaining price at \(h\ge4/5\), and caps \(1/(7d)\) at one, harmless on \(h<4/5\). Lv:20–27 charges \(D_0\) and \(M D_{9/10}/8\), dropping the latter only once \(J>1\) is forced.

**Informative tie.** Bv:89–135, Ov:62–97,131–148, Lv:44–64. Use \(l<a,\ k=(a-l)/(1-l),\ v=(b-a)/(1-a)\). From \(A\) to \(B'\) or \(E\) the slopes of \(X,Y,Z\) are respectively \((1,0,-1)\), \((1,v-1,-v)\). At the two endpoints \(X=a,x\), the first gain, dissent probability and posterior magnitudes have secants
\[
 (1-l^2/(ax))/4,\quad l[(2-tl^2)/(ax)-t]/4,\quad
 2(1-tl^2)/(D(\pm l,a)D(\pm l,x)).
\]
The code computes these without small differences. After the first sign let \(j\) be its magnitude, \(L=(Y-j)_+,\ V=ZD(-j,Y)\). The remaining gain times 16 equals
\[
 (L/Y)[V+2L+L^2/V-(L-V)_+^2/V].
\]
This follows by adding \(g(Y,j)\) to the weighted final gain on dissent, also when the final voter copies. The uncorrected bracket slope is \([V](1-m_0m_1)+[L](2+m_0+m_1)\), \(m_i=L_i/V_i\). Only the confirming branch of \(E\) can require clipping \(L\) or \(L/Y\) at the second endpoint. Their slope then takes the greater of the raw slope and \(-(1-K(l,a))/(1-a)\), precisely minus growth. For first dissent \(j\le K(-7/16,1)<7/16\le Y\) by the scale bound. After first confirmation \(j\ge l\), so an actual second dissent has magnitude below \(7/16\). Thus the correction is needed only after first dissent, and only when \(a<1/2\) and \(L>V\) is possible. Ov:89–93 implements it for L. B and O have \(a>1/2\). Combining the two signs uses the second probability on the slopes and its slope on the first values.

All three test \(U>0\) first. If \(w'=[\theta(1-k)-k]_+\) vanishes throughout, direct comparison avoids dividing by \(1-k\). Otherwise require \(k_{\max}<1\) and multiply by \(k\), with \(k\lambda_l=w'\). The common price core is \([f-\eta g]_+\), \(f=k(1-a)/8,\ g=w'(2a-b)_+^2/(64a)\), times the rate and capped length divided by \(1-a\). B,O may drop the inner positive part since \(2a>b\). L implements the scaled minimum and maximum in \(T\) exactly, or uses the upper bound \(\max(1-v_*,2v_*)\) at zero weight. O credits only wholly left boxes at \(5/8\). L explicitly tests uncredited positivity when \(l>9/16\) is possible. Ov:124–128 may cap \(\xi_2\) at \(3/4\), since the scale clip forces \(\xi_0+tl(3/4)(\gamma+3/4)\le3/4\) when \(\xi_0>0\).

**Charts.** Bv:137–166, Ov:150–181, Lv:66–106. Trailer \(0\le u\le v\le1\) is intersected by upper \(u\), lower \(v\). Ties cover the whole unit square in \(k,v\). Lower endpoints for trailer/tie are \(1/2,9/16\) in B, \(7/16,1/2\) in O and \(3/8,7/16\) in L. The initial scale caps are \(64/225,16/49,64/169\). Except B trailer, intersect by
\[
 t\le 2[1-(\gamma_0-u_0)/(2j)]/[u_0(\gamma_0+u_0)],
\]
where \(\gamma_0=15/8,7/4,13/8\) and \(u_0=7/8,3/4\) for trailer and tie respectively. Indeed \(K(-u_0 w,\gamma w)\) increases with \(\gamma,w\) at fixed \(t\), and \(J\ge\gamma_0/2\) exceeds the largest required tie threshold. Every midpoint retains both closed children, and failed node, width or depth limits abort. L partitions the first axis into width \(1/32\). At each internal jump the left panel uses the actual value of the left-continuous coefficient, and the right panel covers its right limit. Every descendant stays in its panel. Default invocation selects all panels.

Lv:29–43 compares probability products directly in units of \(a_6\), with \(v\in[15/64,3/4]\) or \(m\in[0,1/2]\), \(g\in[13/8,7/4]\), \(tg^2\le1\). The \(J\) test uses the lowest step of \(M\) met by the interval. The split test can return at lower affine factor one, thanks to \(p_R\le p_r\). Changing back preserves probabilities, increases the affine and \(M\) factors and decreases the ratio \((1-zJ)_+/(1-zh)\) whenever needed, since \(J\ge h\).

## Small exclusions and downstream use

[small.cpp:1–30](../suffix_close/small.cpp) imports [small_close:1–28](../small_close/verify.cpp) and [small_open:14–90](../small_open/pair.cpp). In first_d_close units, \(x<d\) misses the main exchange only at \(d\ge2y\) or jointly \(y<17/32,c>49/50,d<3/20\). In the former \(y<1/2,\ d\ge15/16\), so \(h=c,r=d,l=\max(y,e)\). In the latter \(h=c,r=y,l=d\). The root boxes include both boundaries by outward rounding of \(49/50,3/20\). Sorted-rank and scale clipping retain every feasible point. The cap vectors are exactly those in small.md:14–15.

The lower bound evaluates the ascending \(r,h,1\) moment at lower abilities and upper scale plus fifth gain on strongest dissent, always live. Branch mass and strongest dissent weight round down, incoming fifth magnitude up. The unrestricted upper bound raises abilities to the caps and lowers the scale. Pre-strongest magnitude rounds up by monotonicity, suffix input down by decreasing unrestricted gain. At \(K\ge j=K(\pm v,C_{\min})\), convexity and zero gain at one bound \(K G(K)\) by \(jG(j)\) from \(1/2\) and \(G(j)/(4(1-j))\) below, by maximizing \(K(1-K)\) on \([j,1]\). For \(j\ge1\) use zero. Thus anytime uses the correct multipliers and upper \(D\) endpoints. See [small_caps](small_caps.md) for common kernel and scale details.

* [openings:11–17,35–44](../positions/openings.md) uses 10 prefixes, 30 scores by last-pair sorting and 20 by B from \(15/8\). B alone gives \(6\cdot5\cdot4\cdot2=240\) for unrestricted first triples. O strengthens the 30 bound to 20. [threshold:30–53](../positions/threshold.md) uses L outside uniform ties. The split exists there, so \(r\) is the least tied magnitude. Omit \(bca\) if \(b\le r\) by sorting. The separate joint tie criterion and the \(Y\) exclusion are upstream results.
* For omitted \(sct\) against winning \(cba\), at every live \(u<c\) require \(u\ge s\). On 3–1 a favored trailer then gives equality and a favored leader strict loss. On a tie require \(K(u,c)\ge b\), and for \(v=K(-u,c)\) either \(v\ge b\) or \(s=a\) and \(K(-v,b)\ge a\). These are exactly the zero remaining gains on confirmation and dissent. For \(s=b\) the first condition follows from \(u\ge b\). Add the reversed final pair \(hg\) of any retained \(gh,\ g>h\) iff no live fifth history has bias toward the trailer in \((-g,h)\). Endpoints allow reversal.
* [four:18–27,42–51](../four/README.md) and [four_close:14–36](../four_close/README.md) separately require the first/sixth and second/sixth exchanges. Given \(b<x<y\) the three prefixes are \(3456,2456,2356\). Only after the separate exclusions at \(2356\) and \(2456\) may both non-top prefixes use just \(cba\), restoring a copying \(bca\) at \(2456\) as above. The checker enumerates these ranks and the intermediate counts \(20,20,15,7,4,1\) with all six sharpness examples from threshold:57–69.

## Evidence and limits

    .venv/bin/python3 -B n7/audit/ratio_suffix.py --source --replay tmp/n7/independent_audit/full01

[PASS] [Independent checker](ratio_suffix.py) verifies 17 identities, endpoint constants and rank enumeration. The state-likelihood recursion recovers all maximizing suffixes on 139 exact profiles, 62 with a fifth-vote copying equality. Probes include 285 pairs of bounded secants against direct scores, 285 tied and 285 trailer tests, 190 probability tests and 24 upper/lower cap comparisons, including actual final-copy branches. These finite probes test interpretation of the source. Full coverage uses the clean central replays checked by source identifier, current driver hashes, log hashes, exit status and result rows.

| Central full01 driver | Test | Leaves and depth |
|---|---|---|
| suffix_below | trailer, tie | 56,153 at 25 and 15,101,636 at 33 |
| suffix_ordered | trailer, tie | 155,881 at 38 and 40,479,338 at 39 |
| suffix_close | large and small sixth | 171 at 14 and 1 at 0 |
| suffix_close | confirmation and split probabilities | 2,895 at 23 and 439 at 17 |
| suffix_close | trailer, tie | 225,910 at 29 and 53,932,936 at 32 |

No unresolved local gap. These results retain the integer interval computations, conditional suffix comparisons and common opening estimates. Each driver's check.py remains diagnostic.
