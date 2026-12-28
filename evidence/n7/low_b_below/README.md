# Sorting a suffix with $b/c\le17/20$ below two

**Theorem.** In units $p=a_6$, put $C=a_7/p\in[7/4,2]$ and $t=p^2$. Suppose $0<a<b<x<c<y<1$ and $b/c\le17/20$. With prefix $x,y,1,C$, completion $cba$ dominates $bca$, strictly whenever voter five of $bca$ is informative on any tied history. The proof uses directed integer calculations.

## 1. The three possible contributions

Reflect vote one to $+$. Let $h_0,r_0,R_0$ be the magnitudes following $+++-$, $+--+$ and $+-+-$, respectively. Let $q,q'$ be the mass ratios of the latter two to the first. Use the [opening formulas and bounds](open.md). The smallest tied magnitude is $r_0$. Agreement followed by dissent from the third voter gives a tie only when $C$ confirms, leaving magnitude at least $C/2>b$. Hence [suffix dominance](../suffix/README.md) proves the result if $r_0\ge b$ and lets us ignore every history outside these three. In particular, it covers leader-favored 3–1 histories even when $C$ confirms.

Suppose $r_0<b$. Change units by dividing by $c$. Write $h=h_0/c,r=r_0/c,R=R_0/c$, $A=a/c,B=b/c$ and $\theta=tc^2$. Use the normalized posterior formulas $P,K,g$ of [the earlier comparison](../low_b/README.md) with scale parameter $\theta$. Then $h\ge7/16$ since $u\le7/8$ before $C$ and $c\le1$. We have $h<r<B$, $R\ge r$.

At input $w<B$ let $L(w)$ and $T(w)$ be the gains of $1BA$ minus those of $B1A$ on a trailer-favored 3–1 history and on a tie. They are in units of $pc$. For $w\ge B$ use zero as a lower bound for $T$. It suffices to prove
$$
 L(h)+(.56-.37\theta)\min(0,T(r))
       +(.35-.20\theta)\min(0,T(R))>0.                 \tag{1}
$$
The multipliers bound $q,q'$ from above.

## 2. Eliminating the last ability

For suffix $ijA$, the gain to evaluate at $w<B$ is
$$
 g(i,w)+\sum_s P(sw,i)
 \left[g(j,v_s)+\mathbf1_{v_s<j}P(e v_s,j)g(A,K(e v_s,j))\right],
 \quad v_s=K(sw,i).
$$
For $L$ use $s=+1$ only and $e=+1$, since three consecutive confirmations are required to overcome the original leader. For $T$ use both signs and $e=-1$, since after either first ballot the next voter must dissent for the seventh to act. The indicator handles copying. In the trailer case, when $v_s\ge j$ the last vote also copies because $j\ge B>A$.

The first-gain difference is $(1-B)(1-w^2/B)/4$. In the other terms use [monotone endpoints](../dmove/README.md) for each probability and posterior, with outward rounding. The four or fewer signed last-vote terms have a joint lower bound
$$
 \sum_i p_i(A-z_i)_+^2/(4A).
$$
For a positive term use the lower mass and upper magnitude. Omit the term if copying is possible. For a negative term use the negative upper mass and lower magnitude on the active range. Omit an impossible active branch. Thus the same lower function applies uniformly.

Minimize over $0\le A\le B_{\rm hi}$, using the continuous limit zero at zero. Sort the knots $z_i$. Between consecutive knots, four times the bound equals
$$
 P_* A+Q_*+Z_*/A,\quad
 (P_*,Q_*,Z_*)=\sum_{z_i\le A}p_i(1,-2z_i,z_i^2).
$$
Test endpoints and, only for $P_*,Z_*>0$, an interior stationary point if $P_*l^2\le Z_*\le P_*u^2$ on the interval $[l,u]$. The latter value is $Q_*+2\sqrt{P_*Z_*}$. The square-root estimate is lowered until its square is no larger than the exact integer radicand. Only a lower bound is used.

## 3. Covering the history magnitudes

For each box of $(B,\theta)$ the [verifier](tied.cpp) partitions $[7/16,B_{\rm hi}]$ into closed cells. In increasing cell order it records the running minimum of the lower bounds for $L$. In decreasing order it does the same for $\min(0,T)$, including zero if $R\ge B$. It suffices to evaluate $T$ from the lower bound for $r$ onward. For each cell that can contain $r$, use its own bound for $\min(0,T(r))$ and these two running minima.

* For $h$, take all cells up to and including the one containing $r_{\rm hi}-d_h$.
* For $R$, take all cells from the one containing $\max(.685+.30\theta_{\rm lo},r_{\rm lo}+d_R)$ onward, or zero beyond the grid.

Here $d_h,d_R$ are the [certified lower bounds](open.md) for $r-h,R-r$. Use $.02,0$ initially, strengthening both at $B_{\rm lo}\ge.8$ to the larger of these and $.08-.205\theta_{\rm hi},.08-.20\theta_{\rm hi}$. If $B_{\rm lo}\ge.84$ and $r_{\rm hi}\le.795$, also use $.08-.18\theta_{\rm hi}$ for $d_h$. Thus (1) holds if all the resulting integer lower bounds are positive. Independent minima may use different values of $A$, which is conservative.

The unit is $2^{-24}$, with signed overflow traps and 128-bit intermediates for the knot calculation. Initial $B$ ranges have endpoints $.53,.8,.84,.85$ rounded out, with $0\le\theta\le16/49$. In integer units the grid step is the smaller of the $B$ width and half the scale width rounded down, clipped between $\lfloor2^{24}/100000\rfloor$ and $2^{20}$. Bisect unresolved boxes along the larger width after tripling the $B$ width. Run `sh n7/low_b_below/run.sh`. The bound passes in 6,538 boxes of maximum depth 15, evaluating 8,670,040 cells including the intermediate subdivisions. [Exact diagnostics](check.py) separately compare full stopped orders.
