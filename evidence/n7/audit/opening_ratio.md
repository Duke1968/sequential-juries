# Compulsory opening at $C\ge123/50$

**Finding.** The [lower opening](../lower_open/README.md) and [between](../between/README.md) arguments pass the checks below. The first argument extends unchanged in its conclusion to every $C\ge123/50$ by the derivative estimate below. This provides a second route through the $5/2$ and $21/8$ seams. The [position theorem](../third/README.md) is still required to put the strongest fourth. The comparison uses no optimal order classification.

## Domain and opening moment

Set $p=a_6$, $t=p^2$, $C=a_7/p$. Use $p$ as the unit throughout, including while abilities exchange ranks. Letters are as in lower_open. The first ballot is reflected to $+$. Confirmation by $C$ precludes further information because its posterior magnitude is at least $C/2>1$. After dissent from $u$ write $k=K(-u,C)$, $W=(C-u)D(-u,C)$, $D(r,h)=2+tr(h-r)$. Then $Wk=(C-u)^2$, $W\le4k$. The expected correctness above chance in these units, multiplied by $4C$, is $C^2+F+R$, with $F$ the third posterior moment of order two and $R$ the expected $W$-weighted continuation gain. The path stops with the public favorite winning. A subsequent voter can overturn the current favorite only through a dissent, and a ballot clinching the majority selects its own posterior favorite. This justifies telescoping gains.

[Moment sorting](moment.md) and [observation monotonicity](observation7.md) force the unique opening $345$ for $F$ alone. Thus a competing triple requires $R>0$. Take $C_0=2.46$ or $2.5$. From $u\le7/8$ and $k<1$ one has $u>C_0-2$ and
$$t<\frac{u-(C_0-2)}{u(C_0+u)}\le\frac{7/8-(C_0-2)}{(7/8)(C_0+7/8)}.$$
The derivative numerator has sign $(C_0-2)(C_0+2u)-u^2>0$. Use the following closed numerical bounds. The proof applies to all $C\ge C_0$ in each column.

| Quantity | lower_open | between |
|---|---:|---:|
| Upper scale $T$ | .143 | .127 |
| Opening cutoff $m_0$ | .75 | .77 |
| Unanimous minimum $k_0$ | .7925 | .8125 |
| Split minimum $l_0$ after the cutoff | .90 | .923 |
| $F_X,F_Y,F_Z$ lower bound | .1269 | .1289 |
| $F_Y-F_X$ lower bound above cutoff | .023 | .027 |
| $F_Z-F_Y$ lower bound above cutoff | $.0625-.235t$ | $.0625-.232t$ |
| Replacement slope $\alpha$ | .40 | .44 |

For sorted $x,y,d$, or when their minimum exceeds $m_0$, all three observations are active. With $X=x^2,Y=y^2,Z=d^2$, put $U=K(x/2,y)$, $m=K(-x/2,y)$, $P=P(x/2,y)$, $Q=1-P$, $T_2=PU^2+Qm^2$. In differentiating $F$ each of the three terms in $(T_2)_i$ acquires a multiplier, respectively the secant of $H_Z$ on $[m^2,U^2]$, its upper tangent slope $L$, and its lower tangent slope. The spread is at most $.35t$ or $.34t$ by the moment curvature bound. For $X$ only $m_X$ has negative sign. For $Y$ only $P_Y$ is negative. Thus the lower estimate for $F_Y-F_X$ needs only the errors on $P_Y-P_X$ and $m_Y-m_X$, with the $P_Y$ term favorable since the secant is below $L$. This recovers both §1 estimates. At equal abilities the sorted moment is continuous. The integrations use piecewise derivatives only.

## Small openings and fixed-suffix sorting

If $\ell=\min(x,y,d)\le m_0$, sort the triple and replace $\ell$ by the largest remaining ability $b$. A positive gain requires $b>k_0>\ell$. On unanimity the sorted suffix gives an upper bound by [conditional dominance](suffix_base.md). Each active confirmation at ability $h$ raises $v$ by $(h-v)(1-tv^2)/D(v,h)\ge.42(h-v)$. Convexity in $h$ of the current gain plus the remaining quadratic gap bound reduces the induction to $h=v,b$. Its three-vote coefficient is at most $1+.58^2+.58^4<1.45$. On a split use $m\le (1/2-\ell/4)+.2t$ and $m\le(1.06\text{ or }1.051)(1/2-\ell/4)$. The conditional active gain uses the three-vote bound [derived here](active_middle.md). A third dissent has $u\le1/2$ and requires a separate $\frac78 b(b-.98)_+$ allowance when $C_0=2.46$. With this allowance the manuscript's four alternatives bound the two possible agreement histories and both endpoints of the split probability interval.

For the weak-opening test divide by $b^2-\ell^2$. The linear-gap factors increase because their thresholds exceed $\ell$. For the quadratic gap at $L_0=k_0+(1-\ell)/16$ it suffices that $L_0-\ell\ge(b-L_0)(b-\ell)/(2b)$, worst at $b=1,\ell=m_0$. At $b=1$ the unanimity bound is increasing convex in $\ell$ since $L_0>2/3$. The product with $1-q$ is likewise. Split factors are nonnegative decreasing affine functions or products of these. This proves the endpoint reduction in both §2 arguments.

Above the cutoff $m\ge1/8$ and a dissent by voter three gives $u\le K(-1/8,1)<.46$. The live histories are unanimous and split-confirmation, weighted by $A=P P(U,d)$ and $B=Q P(m,d)$. On the former put $u=K(U,d)$, on the latter $s=K(m,d)$ and $l=K(-s,C)$. For $r=u$ or $s$ on the active part $v=K(-r,C)<1$, $D(-r,C)>C-r$, giving
$$
\begin{aligned}
-K(-r,C)'_r&=\tfrac12-t\frac{v(C+2r)-r(C+r)/2}{D(-r,C)}
\ge \tfrac12-t\frac{C_0+(2-C_0/2)r}{C_0-r},\\
-W'(r)/W(r)&\le\frac1{C_0-r}+t\frac{C_0+2r}{C_0-r}.
\end{aligned}
$$
The fractions on the right increase in $r$ and their precursors decrease in $C$. Thus the lower_open constants hold without assuming $C\le5/2$. Use $r\le7/8$ or $s\le.666$. These propagate the logarithmic slope of the unanimous gain and $N'\le-4N$ for the tied gain. Specifically, the adverse derivative in $qH(z)$ is at most $.68\cdot .60q$, absorbed by $-g_l(w,l)$ with more than $4g$ left. The confirmation term has logarithmic slope at most $.6-10/2$. At $l=w$ the agreement branch tends to $H(l)$ and the dissent mass vanishes. This proves monotonicity of both weighted gains through copying. The two adjacent exchanges then improve the score strictly by the §4 moment margins after charging their ballot mass losses. The smaller swap integrates the mass loss exactly. The other compares an affine margin with a convex cost at both scale endpoints.

## Replacing an omitted stronger voter

Sort the last pair. The strongest suffix voter $b$ acts first or second. When second, the first voter $w$ can be assumed above $l$ by conditional sorting. During the exchange $\dot x=1,\dot b=-1$, $k$ decreases, so $w>k$ persists. In the first-slot case the last pair stays sorted. In the second-slot case its first member stays above $m_0$ even if the last pair changes rank. These are precisely the hypotheses for the $H'$ bounds.

For the first slot, writing $z=1-k/b$, direct differentiation of $AWg(b,k)$ gives the normalized cost bound
$$f_1=k[(1.875+.66t)z-(1+(\beta-.65t)b)z^2],$$
using $-k_x\ge.0625-.33t$, $(\log AW)_x\ge\beta-.65t$ and $W\le4k$, with $\beta=.385,.39$. Following confirmation both its probability and the remaining gain increase. For the lower range retain the saving $B(9/16)(h-r_0)_+$, where $r_0=(1+k)/2$ and $h$ acts second. For $h>.75$, $H'(v)\le-.39$ to $z_{\rm dissent}<.059$. Using $D(-l,b)K_b(-l,b)\ge1$ this leaves only the excess $2(.61l-.504)_+(1-l)$ over $9r_0/16$. Its maximum is at most $.106^2/(2\cdot.61)<.01$. For smaller $h$ the cap $.513$ suffices. This accounts for the saving once, on the same fixed suffix. For the second slot the only unanimous cost is bounded by $A f_2$ with $f_2=k(1-[k+.42(l_0-k)_+]^2/b^2)_+$. Declining $b$ helps later gains. The tied cost bounds also cover a copied first ballot.

The active cost bounds $A f_i$ increase in $b$ faster than $\alpha$. Hence at fixed opening the adverse endpoint for $\dot F+\dot R-\alpha(x-b)$ is $b=1$ on the positive-cost piece, and $b=m_0$ on the zero-cost piece. The right-hand side $\alpha(x-b)$ integrates to zero along the complete exchange. The strict margin on every smooth piece gives strict improvement across all ballot thresholds. Sorting the opening again and iterating terminates because its rank sum increases.

## Independent numerical and symbolic checks

1. [Scalar checks](ratio_bounds.py) verify 102 rational inequalities and two exact polynomial bounds for the weighted unanimous derivative. [Original endpoint checks](ratio_endpoints.py) verify 13 identities, both tangent reductions, probability caps, scale and coordinate bounds and all 20 manuscript endpoints. Minimum margins exceed $.001443489$ and $.002041875$ respectively.
2. [Independent exchange check](opening_ratio.py) avoids the endpoint reductions. Put $u=2-.75t$, $R=1+t/8$, $S=(2du+2y-x)R$, $M=32ydu$. Bound $A,B,|B_x|$ by
$$
\frac{(2y+x)(4d+2y+x)R^2u}{M},\qquad
\frac{2(2y-x)S}{M},\qquad
\frac{(2+t)S+2m_*(2y-x)(2+td)u}{M}
$$
with $m_*=.255,.253$ respectively. These follow by bounding each opening ballot probability before multiplication. The direct check uses $F_x\ge x(3-t)^2/32$. Set $b=1$ in the positive-cost case. Replace $r_1$ in $f_2$ by $.58k+.42l_0$, a lower bound. Substitute $k=k_0+(1-d)/4+(1-y)/8+(1-x)/16+\mu t$, $\mu=.92,.97$. Indeed both cubics decrease on the active range. For $f_1$ its derivative is below $-.7$ for $k\ge k_0$. The constant part is concave and the scale term $k(1-k)[.66+.65(1-k)]$ decreases. This absorbs the $9B/32$ derivative in the lower-range tied cost. The affine replacement in $f_2$ gives derivative $1-h^2-1.16kh<0$ with $h=.58k+.42l_0$. If the substituted $k$ exceeds one the active case is empty.
3. Check the resulting polynomial margins after multiplication by $M$, retaining both affine branches of $(.145-x/16-.63t)_+$. On the zero-cost piece bound the positive part by $.145-x/16$. Expand in the tensor Bernstein basis over $[m_0,1]^3\times[0,T]$. All controls of $M$ are positive at the common degree. Ratios of numerator to denominator controls therefore lower-bound each rational margin by convex combination. No subdivision is needed. The 5,472 and 2,772 control ratios respectively give lower bounds $.003290848$ and $.004050038$ across all three cases. This is an additional exact computational check. The original estimates stand independently of it.
