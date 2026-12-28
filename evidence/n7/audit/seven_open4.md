# Increasing openers when the strongest voter is fourth

[seven_fourinc](../seven_fourinc/README.md) holds for any fully informative maximizing incumbent, including a tie with an order containing a copier. Only this incumbent needs the stated informativeness. Its three certified regions in units of $M=a_7$ are

1. $\max(c,d,e)\le1/2$,
2. $x\ge3/4,\ \max(c,d,e)\le5/8$,
3. $x\ge7/8,\ z\ge3/4,\ e<c<d$.

The word is $(x,y,z,1,c,d,e)$. Put $t=M^2$. No assertion for general suffixes follows. The exact example in [check.py](../seven_fourinc/check.py) has $M=1/10$ and $(x,y,z,c,d,e)=(.001,.00097,.8,.69909,.1,.05)$. Independently, both original and reversed orders learn at all seven positions on some live histories. ADO strictly beats the original, which strictly beats the reversal.

## Inputs, ranks and preconditions

Use the **prefix only** in [positions/threshold §1](../positions/threshold.md) from opening13, the [last pair and spacing](suffix_all.md), normalized observation convexity and the one-vote moment. The two-ballot secants and opening moment estimates are rechecked below. The proof imports code for weighted path arithmetic and direct bounds from seven_first, six_front, seven_deep, six_positions and early_two, without assuming those global position theorems. No later largeRatio, copier, position7, opening4 or candidate-selection conclusion is needed. Conversely [u7bca](../u7bca/README.md) uses regions 2 and 3 at its two outer cuts.

Assume $x>y$. Of $6!$ fourth-strongest words, 360 have this inversion. Fully informative optimality implies $d>e$. The remaining 180 divide equally into $e<d<c,\ e<c<d,\ c<e<d$. In the last sector $15e<7c+8d$, since equality already gives strict improvement wherever $c$ learns. A descending opening at $8M\ge13a_6$ contradicts thresholdPrefix. Hence $\max(x,z,c,d)=a_6/M>8/13$. In region 1 the maximum lies in $x,z$, and in regions 2–3 $x$ alone exceeds $8/13$.

Write $r=y/x$. Informativeness at two requires $r>1/2$, with agreement and dissent magnitudes at most $3x/4$. The smaller is $xK(-1/2,r)$ at scale $tx^2$. If $z$ is at or below it, vote three always copies. Otherwise after three the magnitude is at most $1/2+3x/8$ whether active or copying. The strongest then leaves magnitude at least $(1-(1/2+3x/8))/2=1/4-3x/16$ even on dissent. Thus $\max(c,d)>1/4-3x/16$. 

[Trim](../seven_fourinc/verify.cpp#L87) first enforces $e\le d$ and the two other ordered comparisons in each sector. Sector 2 additionally takes the ceiling of the spacing cutoff. It raises $z_l$ to a lower split magnitude, raises the upper-ranked suffix ability's lower endpoint to the copying floor when $x_h\le1/2$, and counts only possible maxima among $x,z,c,d$. If exactly one reaches $8/13$ the floor of that threshold is necessary. All inequalities retain the seams. Each bound uses only a necessary condition on the same original word. Iterating to convergence is unnecessary.

## Direct tests at scale $2^{26}$

[beat](../seven_fourinc/verify.cpp#L82) converts $(x,r)$ to $(x,xr)$ by outward multiplication before quadrupling interval endpoints. Use half expected magnitude, $(\rho-1/2)/M$. [fast::helps](../seven_fourinc/verify.cpp#L72) upper-bounds the unstopped incumbent by taking upper abilities and lower $t$, then subtracts a lower bound on the unused gains. Every observation increases signed posterior spread with ability and contracts it with $t$ at fixed mean. Continuation gain above the input half-magnitude decreases with magnitude by convexity and agreement with the linear payoff above all abilities. Thus the two recursions in [early_two](../early_two/verify.cpp#L94) can respectively round magnitudes down or up and average toward the larger or smaller child.

[loss](../seven_deep/verify.cpp#L30) holds counts toward and against the posterior favorite. Confirmation increments the first. Dissent swaps them before incrementing the new favorite's count, as the posterior favorite always matches the last vote. At quota use the lower unstopped continuation. At six live votes no future gain can be lost. When the confirmation lower bound equals one, omit dissent. Sorting both endpoint vectors separately encloses each order statistic. [lower](../six_positions/bounds.cpp#L44) uses lower abilities and upper $t$ for the unstopped prefixes $3456,345621,346521,245631$. Four ballots incur no earlier loss. For six ballots subtract the upper missed two gains on 4–0 or one on 4–1, with zero on 2–2 through four. Each prefix extends to a feasible order whose later gains are nonnegative. The direct test demands strict separation.

**Cancellation test.** [Lines 39–68](../seven_fourinc/verify.cpp#L39) require $x_h\le1/4$, $z_l\ge\max(x_h,c_h,d_h)$ and $\max(c_h,d_h)\le1/2$. In the present domain then $z>8/13$. In particular $z$ is active and is the penultimate rank. Let $Z=z^2$ and $B$ the squared magnitude after two. For the one-vote second moment $H$ at $z$,
$$
 H(B)-Z/4=\frac B4\left(3-\frac{t(Z-B)[4-t(3B+Z)]}{(2-tB)^2-t^2 ZB}\right).
$$
The mean old $B$ is at most $(3x^2+4y^2)/16\le(4x^2+3y^2)/16$. Use $B_m=9x_h^2/16$ pointwise. The subtracted product uses $(Z_l-B_m)_+$, denominator bounded above by 4 and $t_l[4-t_l(3B_m+Z_h)]$ because $3B_m+Z_h<2$. Floors lower the subtraction. For ADO, ranks 3,4 precede $z$. Bound their mean square below at lower abilities and upper scale. Convexity permits the tangent at zero of slope $(3-tZ)/4+(tZ)^2/16$, minimized at upper $tZ$. Thus the common $Z/4$ cancels. Division of the resulting difference by four converts to the score through four.

Only dissent by vote four can leave further gain. Write $s=(1-u)/D,\ D=2-tu(1+u)$ from input $u$. Its probability is $sD^2/4$. Bound the remaining gain by the unstopped convex decreasing continuation $G$ at upper abilities and lower scale. It vanishes at $W=\max(c_h,d_h)\ge e_h$. For $s_l<W$, use the lesser of the probability bound and the chord bound
$$
 \frac{D_h^2}{4(W-s_l)}\max_{s_l\le q\le W}q(W-q)
$$
as multiplier of $G(s_l)$. On the integer grid choose $\max(s_l,\lceil W/2\rceil)$ and add one numerator unit, covering the possible quarter-unit loss. When $s_l\ge W$ use zero. Mixing at votes three and two maximizes the affine average. The code demands the old bound plus four times this gain upper bound strictly below the new one.


## Reversal at scale $2^{24}$

[Swap::diff](../seven_fourinc/verify.cpp#L7) uses local scale $T=tx^2$ only for votes one and two. The third and later votes use the original $t$. With $\delta=1-r$ denote old and new opening data by $(Q,V,f)$ and $(P,U,a)$ in units of $x$. Cross-multiplication checks $L=(Q-P)/\delta$, $D_V=(U-V)/\delta$, $D_f=(a-f)/\delta$ in lines 25–27, all positive. Write $F$ for the divided improvement of the opening second moment in these units. For
$$
 F_*=\frac{1+r}{16}\left(1-\frac{T(1+(1-T)r^2)}4\right),
\quad A=(8-T)^2-4T^2r^2,\quad C=(8-Tr^2)^2-4T^2r^2,
$$
both denominators are at least 45. The polynomial $64AC(F-F_*)/[T^2(1+r)]$ after cancellation has 45 tensor Bernstein coefficients of bidegree $(8,4)$ in $(2r-1,T)$, all at least 135. This independently verifies the [moment bound](../six_fourinc/moment.md), including $T=0$ by the cleared identity. The factor $T[1+(1-T)r^2]$ increases weakly in both variables, so upper endpoints in the subtraction are safe.

Let $H$ include copying by $z$ via $H(B)=B$ above $Z$. For $b=tB$, $j=t(Z-B)/(1-b)$ on the active piece, differentiation of the displayed moment identity gives the slope in [line 11](../seven_fourinc/verify.cpp#L11). Its partial numerators over $(4-jb)^3$ are $2[8+2bj(1-j)+j(2-j)^2]$ and $-4(1-b)(2+b)(2-j)$. The slope therefore increases with $B$, jumping weakly up to one at copying. Here $B\le9/16$. Clipping $j$ to $[0,1]$ and including one whenever copying is possible encloses the right slope. Write $H_v=H(x^2v^2)$ and $s,g$ for the right slopes at $x^2V^2,x^2f^2$. Through three the divided change is
$$
 P(H_U-H_V)/\delta +(1-Q)(H_a-H_f)/\delta-L(H_V-H_a).
$$
Use supports at $V,f,V$ respectively. Regroup the common slope $s$ and use $F\ge F_*$. The strongest maps squared input $B$ to mean magnitude $(1+B)/2$, yielding
$$
 G=\frac{x^2}{2}[sF_*-(s-g)(1-Q)D_f(a+f)].
$$
No gain has yet been suppressed. Since $s\ge g$, taking the positive part of their interval difference is safe.

**Weighted continuation.** [go](../seven_first/high.cpp#L35) starts at margin 2 or 0 with mass secants $-L,L$. On the split the mass-to-magnitude ratios reduce to $D_-^2/(4rx),D_-^2/(4x)$ in the respective unit systems of the opening formulas. The limits cover zero mass. Each ratio stays bounded by its entrance bound along descendants. Confirmation weakly increases magnitude. In dissent the new ratio is prior mass times $D_-^2/(4h)$, with $vD_-^2/(4h)\le1$ on activity. In particular for each endpoint the mass times the probability secant is bounded by $3/4$ times the corresponding ratio bound. On activity this follows from $P'\le3/(4h)$. For an endpoint $v>h$ the active fraction in a crossing secant is at most $h/v$.

For old and new active magnitudes $v,u$ the confirmation probability divided difference in the magnitude coordinate is $[2+t(h^2-v^2-vu-u^2)]/(4h)$. Use zero as additional lower bound on copying. [bypass](../six_front/verify.cpp#L39) clips inputs to $h$ and differences $KD=h\pm v$ using arithmetic endpoint averages. Include slope one for copying confirmation and zero for dissent. Crossing gives a weighted average. Both product-rule arrangements and any available direct quotient enclose the same numerator, so intersection is sound. The gain $(h-v)_+^2/(2h)$ has negative secant equal to the segment mean of $(1-v/h)_+$. Its three clipped cases in sl cover equality and zero ability. Skip the third gain and retain only the over-ability correction at four, identically zero here. Add gains from positions five through seven until $|m|+2+k\ge8$, exactly quota, updating $m$ to $m+1$ or $1-m$. A copied last ballot on a live tie reaches the guard before any extra array access.

**Endpoint qualification.** Only $r<1$ is asserted. The algorithm does not create zero-width $r=1$ cells. A right slope at a copying kink need not give the inward derivative when $r$ is varied. For instance, with $(x,r,z,c,d,e,t)=(7/8,1,7/32,5/8,1/2,1/5,0)$, the singleton code gives $711067/2^{24}$, above the actual inward derivative $2533531579/2^{36}$. The closed cell $r\in[1-2^{-24},1]$ gives $224135/2^{24}$ below that derivative. This diagnostic concerns only the inadmissible singleton. All physical comparisons divide by strictly positive $\delta$.

## Products and independent checks

[Lines 104–149](../seven_fourinc/verify.cpp#L104) use $k=12i+3j+s$ for the 96 primary roots, with $x$ eighths, $z$ quarters, $r\in[1/2,1]$, unit $t$ and suffix cap $1/2$ through $i=5$, then $5/8$. Equality at $x=3/4$ is covered by $i=6$. Exactly 24 roots with $i<4,j<2$ fail the ratio test. Independent interior representatives pass trim in all remaining roots. Each nonempty box tries direct, then exchange for $x_l\ge1/128$, then splits a widest weighted side with weights $(5,5,5,3,3,2,2)$. Both closed halves are visited. Impossible trims return before the count. For nonempty roots $v-2L+1$ counts trimmed children from visits $v$ and successful leaves $L$. Resource guards precede tests, with limits $10^8$ and depth 65. The two fixed grids use outward floors, ceilings and sign-aware interval operations with positive denominator guards and signed overflow traps.

The default driver **omits** chart 96 by design. It is required separately. Chart 94 and chart 96 both print 7/3/1, but chart 96 raises all suffix caps to 1 and fills the $d>5/8$ gap on $x\ge7/8,z\ge3/4,e<c<d$. The two commands and products are distinct. The remaining strip used in u7bca below $x=7/8$ needs that later proof.

| Verified product | Nonempty roots | Visits | Depth | Swaps | Direct |
|---|---:|---:|---:|---:|---:|
| Default charts 0–95 | 72 | 48,115,797 | 34 | 14,812,530 | 9,243,567 |
| Chart 94 within default | 1 | 72,199 | 20 | 36,100 | 0 |
| Separate 96 | 1 | 43,617,641 | 32 | 19,204,543 | 2,604,278 |

Run `.venv/bin/python3 -B n7/audit/seven_open4.py tmp/n7/independent_audit`. The [checker](seven_open4.py) matched 16 inputs to the initial archive and verified both full01 receipts, including commands, driver and log hashes, success, the two diagnostics, chart order, empties and all eight subtotals. It rejects interchanging the identically labeled charts. Total visits 91,733,438. The 167 independent state-integration probes checked all four direct prefix bounds, 48 cancellation and chord bounds, 133 weighted bounds separated into the through-four, agreement-tail and split-tail contributions, and 21 one-sided diagonal cases. These calculations complement the exhaustive interval runs.
