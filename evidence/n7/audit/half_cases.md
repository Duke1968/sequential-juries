# At least five voters weak

**Finding.** [Ten openings](../seven_twohigh/top.md#L3) concern every maximizing permutation. The [four-word reduction](../half_four/README.md#L3) concerns representatives, with ties restored separately. Normalize by $M=a_7$, put $T=M^2$, $H=a_6/M$ and count equality at $1/2$ as weak. Write $D(s,h)=2+Ts(h-s)$, $K=(h+s)/D$ and $P=(h+s)D/(4h)$ for an active sign. The independent checker below uses direct rational likelihoods to verify each of the four strict witnesses against all 60 completions of the ten prefixes.

## Why fourth, then why rank 5 third

* At $C=1/H\ge3/2$, [third-halves](../third_halves/README.md) excludes strongest third. Otherwise use only the strongest-position exclusions [audited here](positions.md), independent of their later opening counts. In $(x,y,1,w,c,d,e)$, [third-low](../seven_thirdlow/copier.md#L3) requires $w>1/2$, hence $w=H>2/3$. The opener and maximum observe. Deleting a copying second voter would put the maximum second in a [six-list optimum](../six_positions/README.md#L5). The fourth voter observes on strongest dissent since its input is then at most $1/2$. Any later copier deletion forces $y>2/3$ by [six-wtail](../six_wtail/README.md#L3), impossible. These deletion arguments work on the remaining abilities by deferral and extension. Hence $d>e$ and $15e<7c+8d$ by [suffix necessity](../suffix_all/README.md#L16) for $c<e$ and directly otherwise.
* At $C\ge13/8$ use [the threshold theorem](../positions/threshold.md#L5) for the ten prefixes and [four-close](../four_close/README.md#L3) for sufficiency. This includes $q=6$. Otherwise exactly five are weak and $H>8/13$. In $(x,y,z,1,c,d,e)$ deleting a copier before fourth would require two remaining nonmaximal abilities above half by six-wtail. Deleting a tail copier keeps $H$ by [informative rank](../six_all/README.md#L3) and forces the increasing prefix ending $56$ by [six positions](../six_positions/README.md#L13). For seven informative positions, $d>e$ rules out $H=e$. If $H=x$ or $H=z$, [seven-fourinc](../seven_fourinc/README.md#L3) requires $x<y$, excluding the former. The remaining possible locations $y,c,d$ are the direct tests below.

### Exchange at third

[Three charts](../seven_twohigh/README.md#L15). For $(x,y,1,w,c,d,e)$, opening magnitude $a$ is at most $1/4$ on a split and $3/8$ on agreement. The closed $(a_{\max},w_{\min})$ pairs $(1/4,2/3),(21/64,2/3),(3/8,11/16)$ each imply $(1+a)/2\le w$. Thus both orders are active through four, including zero-mass dissent on equality.

[Secants](../seven_twohigh/verify.cpp#L29). Put $X=a^2,\ A=TX,\ E_h=(2-A)^2-AT h^2,\ J_h=X+(h^2-X)(1-A)^2/E_h$. Through-four expected magnitude changes by

$$
\frac{1-J_1/w-(1+w)L}{2}
\quad\text{per unit }1-w,\qquad L=\frac{4(1-A)^3}{E_1E_w}.
$$

Indeed $\sum PK^2=J_h$. [Moment derivatives](no_fifth.md) allow $a_U$ and scale zero for upper bounds on $J_1$. Since $E_h\ge(1-A)(4-A)$, $L\le(1-A/2)/4$ follows from $(1-A/2)(4-A)^2-16(1-A)=A^2(5-A/2)$. The checker differences $DK=h+s$ and $P$ directly. Omit only unanimous fourth decisions. The [weighted recursion](../seven_first/high.cpp#L35) carries mass/magnitude via $P/K=D^2/(4h)$ even in the zero-mass limit, as [checked for the same tail](q4_middle.md).

The alternative [lines 7–27, 54–58](../seven_twohigh/verify.cpp#L7) uses the mean product identity $\Delta(lF)=\Delta l\,\bar F+\bar l\,\Delta v\,F[v,v']$. It requires $c,d\ge1/128$. Differentiate the active branches, omit children reaching four, and take the hull with copying. At five a copy advances the lead by one, stopping for lead two. At six copying suppresses all later gains since $e\le d$. The seventh gain uses the clipped derivative without dividing by a vanishing ability. Continuity at every seam follows from vanishing dissent mass.

### Direct tests

* [Band](../seven_twohigh/band.cpp#L6) is needed only for $w<11/16,\ a_{\rm agree}>21/64$, hence $x/2+y>21/32$. This choice depends only on abilities. Propagate this linear bound and the agreement bound outward, retaining equality. Both direct tests compare unconditional scores.
* [Top](../seven_twohigh/top.cpp#L20) relaxes activity to $2y\ge x$ and $z\ge K(-x/2,y)$ since split minimizes the input. Sectors 0 and 1 place $H$ at $c,d$. For $H=y$ divide $x$ into eighths up to $1/2$, splitting $z$ at $3/8$. Each last $x$ interval further splits $c$ into four and $y$ at $3/4$, giving $2+6+16=24$ charts. Both drivers propagate $e\le d$ and round $(7c_U+8d_U)/15$ up.
* [Top lines 6–19](../seven_twohigh/top.cpp#L6) raise only incumbent $e$ to $\min(e_U,d)$, changing its lower endpoint to $\min(e_U,d_L)$. The structured binding copies the array, preserving the original rank intervals. [Stopped bounds](first_seven.md#L19) use unstopped upper minus lower lost gain against $3456,345621,245631,235641$. Completion adds nonnegative gain. Strict separation is mandatory.

## First–sixth promotion

For $(x,y,H,1,b,c,a)$ with $a<b<c<y\le1/2,\ x<c$, fourth confirmation freezes the suffix. On split the second magnitude is at most $1/4$, so third confirmation gives at most $5/8$. The smallest tie input $r_0$ occurs on $+--+$ up to reflection and is at least $3/16$. The other split tie has weaker third magnitude, and $++--$ leaves at least $1/2$. For $b\le r_0$ use [conditional sorting](../suffix/README.md#L103). Otherwise $c\ge b>3/16$, $\beta=b/c>3/8$.

[Firstb](../half_firstb/verify.cpp#L6) promotes $c$ and compares in $4(\rho-1/2)/(Mc\delta)$ units, $\delta=c-x,\ X=x/c$. Interpolate the opener from $x$ to $c$. Denote its agreement mass by $p$ and the second magnitudes by $U\ge m$. Differentiate $pJ_H(U^2)+(1-p)J_H(m^2)$ in squared opener. By [convexity](moment.md) replace both the secant and the upper slope by $J'_H(m^2)$ since $p,U$ increase. This gives at least $J'_H(0)J'_y(0)/4$ as the inner derivative is positive. Integration gives $(1+X)J'_H(0)J'_y(0)/4$ with $J'_h(0)=(3-Th^2+T^2h^4/4)/4$.

* [Lines 12–44](../half_firstb/verify.cpp#L12). For voter two, $0\le\partial_s K\le1/2$ since $|s|\le y/2$. For voters three and four this derivative is at most one. At fourth dissent $u\le11/16$, the numerator of $1-\partial_s K(-u,1)$ is $2+T(1-2u-5u^2)+T^2u^2(1+u)^2$. It decreases in $u$ as $(1+u)(1+2u)<5$. At the upper endpoint it decreases in $T$ and stays positive. With old and new inputs $k,k'$ to five, the code uses $\theta$ for the clipping secant of $\min(k,b)$, inclusive at equality. The signed fifth loss is the exact product difference with $W=K(-u,1)D(-u,1)^2/4$. Include zero where $k\ge c$ makes all old tail gains vanish.
* [Lines 45–71](../half_firstb/verify.cpp#L45). For second and third relative signs $I,j$ followed by fourth dissent, all fifth signs survive when $I=-1$, only $l=j$ when $I=1$. The sixth sign needed for a tie is $i=I$. Use $m,n$ for original and new masses through five divided by $c$, $n=m-(1-X)f$. With outputs $r,s$, $\gamma=(s-r)/\delta,\ z=r/c,\ w=\min(1,s/x)$, the exact sixth loss is $[m(1-z)^2-nX(1-w)^2]/(1-X)$. Substitution of $\gamma\ge(Xw-z)/(1-X)$ bounds it above. The sixth probability difference likewise increases in this substitution for $i=-1$. For $i=1$ on a copy it is nonpositive.
* [Lines 72–87](../half_firstb/verify.cpp#L72). The fifth update including copying is 1-Lipschitz, hence $|\gamma|\le1/4$. For sixth ability at most $1/2$, the active prior slope is at most $2/3$ on either sign. The old minus new output divided by $\delta$ is therefore at least $2(1-Tc^2)/(2+Tc^2/4)^2-2|\gamma|/3>0$ by segment integration. On a new confirming copy, $I=1,l=j$ forces $\gamma\le0$ and the old confirmation output exceeds or equals $r\ge s$. Copied dissent has zero new weight. Thus for old and new outputs $h,g$ the positive seventh loss increases with $a$ by factoring out $(a-h)^2/a$ and using decreasing $(a-g)/(a-h)$ when $a>h\ge g$. Raise $a$ to $b$ and subtract the squared-gap saving with the better of the derivative and exact secants [derived here](../first_b_below/README.md#L118). The checker verifies both retained secant identities and the seventh square expansion.
* [Charts](../half_firstb/verify.cpp#L96) enforce $c\le y,\ b>r_0$ and split at $X=\beta$ and $\beta=17/20$ with shared endpoints. The $X\ge\beta$ panels reach $\beta=4/5$ rounded down. At $X=1$ only the continuous upper estimates are used. The conclusion requires $x<c$.

## Middle prefix and final ranks

[Middle](../half_middle/README.md#L11) addresses $a<b<x<c<y\le1/2,\ B=b/c\le4/5$. Assume $r_0<b$. Let $h_0,r_0,R_0$ correspond to $+++-,+--+,+-+-$ respectively and divide each by $c$. Then $5/16\le h<r<R$ since third agreement gives at most $11/16$. Set $t=Tc^2$. For $m=K(-x/2,y)$, $\partial_Tm\le(1/4)^2(3/4)/(2-3/16)<.026$, hence third confirmation on split gives $s\le.625-x/8+.013T$. For $x\le.2$ the upper endpoint is at least $.6$, so

$$r_0\ge(.375+x/8-.013T)/(2-.96T)\ge x.$$

The second inequality holds at all four rectangle corners after clearing its denominator, contradicting $r_0<b<x$. With $x>.2$, use $s\le.6+.013T$ instead. Then $r\ge2r_0\ge.4/(1-.4375T)\ge.4/(1-1.75t)$. The cross-product surplus is $.008T+.011375T^2$.

* [Opening tests](../half_middle/verify.cpp#L19) multiply path probabilities, dividing the latter two by the first. Each of seven rows uses $x\le y,\ r_0<x,\ \max(x,r_0/U)\le c\le\min(y,x/L)$. For separation bounds maximize $c(f-gTc^2)$ at $T_L$ and use derivative sign or full interval. Lower cutoffs use the same floor in both stages. The base row $L=.40,U=.801$ covers all feasible $r<B\le.80$ including rounding.
* [Knot minimizer](../low_b_below/tied.cpp#L56) subtracts suffix $B1A$ from $1BA$ with $A=a/c$. On trailer 3–1 only confirmations continue. On a tie both fifth signs survive, then only dissent. A second copy either stops or leaves magnitude above $A$. First gain difference is $(1-B)(1-w^2/B)/4$. For terminal terms use upper knots and lower positive masses, omit uncertain positive terms, and take the opposite endpoints for negative terms. Between consecutive knots the scaled objective is $Px+Q+Z/x$. Minimize at endpoints and, for $P,Z>0$, also at $x^2=Z/P$. Negative terms have positive knots since the second voter is one and its input at most $.8$ up to rounding. Positive knots require strict activity. Thus no zero denominator occurs. Signed division floors $Z/x$, and the square-root seed is corrected downward by exact squaring. An underestimate is safe. With $S=2^{24}$, $|Q|\le8S^2$, $|Z|\le4S^3$, $PZ\le16S^4$ fits signed 128-bit. On each segment $|Z/x|\le4S^2$.
* [Lines 67–119](../half_middle/verify.cpp#L67) take minimum trailer gain through the last compatible $h$ cell and minimum nonpositive tie gains on the $r$ cell and from $\max(r_L+\inf(R-r),.55+.70t_L)$ onward. For $R\ge B$ zero suffices. Upper probability ratios multiply nonpositive gains. The strict weighted test covers all $t\in[0,1/4]$ and six adjacent $B$ panels. Equality $r_0=b$ uses sorting.

Of 60 completions [suffix-half](../suffix_half/README.md#L3) leaves 20 representatives. [Second–sixth](../half_second/README.md#L3) removes $bca$ when $y<c$ and $b>r_0$, otherwise use sorting when $b\le r_0$. [First–sixth](../half_firstd/README.md#L3) forces $x>b$ on descending suffixes, leaving $3456210,2456310,2356410$. For $bca$ with $y>c$ and $x>c$ retain $3456120$. The other cases either promote $c$ or have $b<x<c,\ B<4/5$, precisely $2456130$, strictly dominated here since $b>r_0$. At equality $B=4/5$ both tests apply. [Equality restoration](../half_four/README.md#L25) is required for the full maximizing set.

## Replay

From the root run the following. The optional flag is for reviewing the two completed suffix jobs while the 24 opening traversals run.

    .venv/bin/python3 -B n7/audit/half_cases.py --replay tmp/n7/independent_audit/full01 --half-only
    .venv/bin/python3 -B n7/audit/half_cases.py --replay tmp/n7/independent_audit/full01

The first run passed 26 identities, 24 chart domains, the rank filter, four exact witnesses and both receipts. [Promotion intervals](../first_b_close/bca.cpp#L9) and [knot intervals](../low_b_below/tied.cpp#L13) use signed floor and ceiling with positive divisors at $2^{24}$. The third exchange uses the same scale. Direct tests use $2^{26}$. Midpoint children retain both endpoints and unresolved limits fail. Safety of long signed products depends on trapped builds. These calculations and the linked earlier proofs remain necessary.
