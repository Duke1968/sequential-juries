# A weak third voter, strongest fourth, one high voter in the opening pair

**Finding.** No defect found in the three exclusions or their interval source. The high-first exclusion includes optimality ties with copiers. High-second comparisons address the all-informative candidates. They do not discard an interleaving in which the weak third voter always copies.

## Domain and dependency order

Divide abilities by $M=a_7$, use $t=M^2$, and call a normalized ability weak when at most $1/2$. Assume exactly four weak voters, ordered $(x,y,z,1,c,d,e)$ with $z$ weak and exactly one of $x,y$ high. Denote the high suffix ability by $w$. The cases with zero or two high opening voters require [weak_triple](../weak_triple/README.md) and [q4xy](q4_xy.md) separately.

* [Copiers](../six_positions/seven.md). The opening vote is informative, as is the strongest. In a maximizing order with a copier the informative subsequence begins with an increasing pair and the strongest is third or fourth within that subsequence. If $x$ is high this is impossible because either the next informative voter is weak or the strongest is second. For high $y$, use the separate copier and slot theorems for ties.
* In the all-informative case the [ratio theorem](../positions/threshold.md) requires $a_6/M>8/13$, since otherwise the third position is occupied by $a_6$. Here $a_6/M=\max(x,y,w)$. By [last-pair sorting](suffix_all.md) we need $d>e$, strictly, since a live informative sixth vote gives a strict sorting history if the pair is inverted. Sorting leaves the sectors $e<d<c$, $e<c<d$ and $c<e<d$. In the last, [spacing](suffix_all.md) requires $15e<7c+8d$.
* Exhaustive rank enumeration finds 24 words per sector and placement of the sole high opening voter. With high second, each sector splits into 12 words per relative ordering of $y,w$. For $c<e<d$ the smallest suffix voter acts first. Apply the [restricted suffix argument](q4_suffix.md) and then t4y. The stronger q4credit theorem would suffice on its own here. For the other two sectors apply q4y. These uses need no conclusion about the ultimate eight orders.

## High opener

Write $r=y/x,\ T=tx^2$. Informativeness gives $1/2<r<1$. The least possible magnitude after two is
$$
 x(r-1/2)/[2-T(r+1/2)/2],
$$
so $z$ must strictly exceed it. In [q4opener/verify.cpp](../q4opener/verify.cpp) the three sectors each use all 16 ordered pairs of closed eighths covering $x,w\in[1/2,1]$. The other suffix voters and $z$ use $[0,1/2]$, $r\in[1/2,1],t\in[0,1]$. The two divisions at lines 10–11 round upward to impose $xr\le1/2$. The inherited [trim](../seven_fourinc/verify.cpp) lines 87–103 enforces the sector ordering, outward spacing bound and closed third-voter condition. It tests $x,z,c,d$ for the runner-up, which suffices since $x\ge y,d\ge e$. When exactly one upper endpoint qualifies the new lower endpoint is floored. The extra cut for $x_{\rm hi}\le1/2$ does not affect the strict domain. The 48 labels are bijective by $16s+4(i-4)+j-4$.

**Direct rival.** Lines 70–86 of the inherited code first change $(x,r)$ to $(x,xr)$ and convert from $2^{24}$ to $2^{26}$ units by multiplying both endpoints by four. The small-opening branch requires $x_{\rm hi}\le1/4$, impossible here. The other branch subtracts a lower stopping loss from the old unstopped score and compares with stopped lower bounds on $3456,345621,346521,245631$ in sorted ranks. Sorting lower and upper endpoints separately encloses each order statistic. Completing any victorious prefix cannot decrease correctness. The shared score and stopping bounds are detailed below.

**Exchange.** For the old and reversed first pair in units of $x$ let $(Q,V,f)$ and $(P,U,a)$ denote the agreement probability and magnitudes after agreement and disagreement. Divide changes by $\delta=1-r>0$. The checker rederives $L=(Q-P)/\delta$, $D_V=(U-V)/\delta$ and $D_f=(a-f)/\delta$ in [seven_fourinc lines 7–33](../seven_fourinc/verify.cpp), including positivity by the displayed positive factors for $r\le1,T\le1$. The inherited [two-vote moment bound](../six_fourinc/moment.md) is checked independently by clearing both denominators $A,B\ge45$. The residual after removing $T^2(1+r)$ from $64AB(F-f_*)$ has lower bound $-644u^2+1404u-256$ with $u=r^2$. Indeed the quartic term costs at most $4u^2$, the cubic term is nonnegative, $284T^2\ge35T^3$ and the linear coefficient is at least 1404. Concavity gives minimum $219/4$ on $[1/4,1]$. Thus the squared-magnitude divided gain through two is at least
$$
 f_*=(1+r)\big[1-T(1+(1-T)r^2)/4\big]/16.
$$
The subtracted factor increases in $T,r$.

Write $H_z(B)$ for the one-vote second moment in $M$ units. For the active derivative use $b=tB$, $j=t(z^2-B)/(1-b)$, $D=4-bj$. The two partial derivatives of $H_z'$ multiplied by $D^3$ are $2[8+2bj(1-j)+j(2-j)^2]$ and $-4(1-b)(2+b)(2-j)$. Hence the slope computation may take opposite endpoints and use upper slope one at the copy seam. With $s=H'_{z,+}(x^2V^2)$ and $g=H'_{z,+}(x^2f^2)$ we have $s\ge g$. In the exact third-vote difference
$$
 P(H_U-H_V)/\delta+(1-Q)(H_a-H_f)/\delta-L(H_V-H_a),\qquad H_i=H_z(x^2 i^2),
$$
apply supporting lines at $V$ to terms one and three, at $f$ to term two. The strongest voter turns squared input $B$ into mean magnitude $(1+B)/2$. This proves the lower bound in **full magnitude** units
$$
 \frac{x^2}{2}\{s f_*-(s-g)(1-Q)D_f(a+f)\}.
$$

For the remaining gain use the [weighted secant kernel](first_seven.md) in seven_first/high.cpp lines 32–65 and six_front/verify.cpp lines 20–49. The old and new split mass-to-magnitude bounds are respectively $D_r(-1/2)^2/(4rx)$ and $D_1(-r/2)^2/(4x)$ in opening units with scale $T$. They follow from $P/K=D^2/(4h)$ and remain valid as the old split disappears. The member scale for subsequent transitions is $t$, independent of the local opening scale $T$. A bound $R\le Jv$ on path mass propagates since confirmation preserves or increases magnitude, and for dissent $vD_h(-v)^2/(4h)\le1$. Thus either weighted probability secant is bounded by $3J/4$, also across a copy endpoint by clipping the active length. Both endpoint product formulas enclose the same divided gain. Magnitude slopes extend by the hull with 1 for copying and 0 for a vanished dissent. The gain uses the secant of $(h-v)_+^2/(2h)$ including the crossing case. The first two transitions propagate weights only, since the fourth-vote copy correction vanishes for the strongest. Continue with signed lead $m\mapsto 1\pm m$ and stop when count plus absolute lead reaches eight. The sum is tested strictly above zero.

All swap operations use outward signed scale $2^{24}$ in five_positions/fifth.cpp lines 6–46. Products take four corners, division checks positive denominators, and the correction for a negative remainder implements floor. The optional direct secant quotient is used only when $\delta_{\rm lo}>0$. The disjunction is tested before splitting with weights $(5,5,5,3,3,2,2)$.

## High second voter

For scale $t$, write $D_h(u)=2+tu(h-u)$, $K_h(u)=(h+u)/D_h(u)$, $P_h(u)=(h+u)D_h(u)/(4h)$ on active inputs. Set $q=x/2,\ v=K_y(q),\ m=K_y(-q)$. Since $q\le1/4<y$, both branches occur. An informative third voter needs $z>m$.

* [q4y](../q4y/verify.cpp) uses suffix $(w,l,e)$ or $(l,w,e)$ with $e\le l$. The proof raises the final voter to $l$, increasing the last live gain $(e-v)_+^2/(4e)$ at each input independently. Sector 0 or 1 has $y\ge w$ and sector 2 or 3 has $w\ge y$. Even sectors place $w$ first in the suffix. Boxes start $x,z,l\in[0,1/2]$, smaller high voter in $[1/2,1]$, larger high voter in $[8/13,1]$ rounded downward, $t\in[0,1]$. Intersect with the chosen ordering and $z\ge m$. Split with weights $(3,5,6,5,3,2)$.
* [t4y](../t4y/verify.cpp) uses suffix $(a,w,b)$ with $a<b\le1/2$. The restricted q4suffix proof leaves only present $++--$ with $J<w$ and present $+--+$ with $r<a$. Thus $z>v\ge y/2\ge1/4$ and
$$
 J=K_1(K_z(-v)),\qquad r=K_1(-K_z(m))\ge1/4,
$$
since $K_z(m)\le z\le1/2$. Use sectors 1 and 3, $l=b$, with $z,b,a\in[1/4,1/2]$, the other bounds as above. Lines 52–72 use the weak inequalities $z\ge v,\ w\ge J,\ r\le a\le b$. At $z=v$ the agreement dissent disappears and the formal dissent magnitude zero only enlarges coverage. At $J=w$ the high suffix voter copies, and at $r=a$ the first suffix voter copies on every tie. The earlier comparisons cover those boundaries. Weights are $(3,5,6,5,3,2,3)$. No increase in $a$ is assumed.

Both challengers use the six-vote prefix $(x,s,h,1,\max(z,l),\min(z,l))$ with $s=\min(y,w),h=\max(y,w)$. Adding the unused voter is feasible and cannot reduce the score.

### Through four

The first four voters have score $4(\rho-1/2)/M=1+$ the mean squared magnitude after three. For squared input $B$ and active $d$,
$$
 H_d(B)=B+\frac{(d^2-B)(1-tB)^2}{4(1-tB)-t^2B(d^2-B)}.
$$
On copying $H_d(B)=B$. The active derivative in $d^2$ is at least $(1-tB)/4$ by bounding the squared denominator above by $16(1-tB)^2$. The active $B$-slope increases from $(3-td^2)/4+(td^2)^2/16$. Its slack below $1-(1-tB)/4$, multiplied by $4(4-bj)^2$, equals $j(1-b)(2+b)[8-j(2+b)]\ge0$ with the previous $b,j$ for $d$. This upper slope is used only on the active segment of $H_h$.

For either signed $u=\pm q$ set $V=K_y(u)^2,\ V'=K_s(u)^2$. Since $V'\le V\le h^2$, insert $H_h(V)$ to get
$$
 H_h(V')-H_z(V)\ge\frac{1-tV}{4}\{h^2-\max(z^2,V)\}
 -\left(1-\frac{1-tV}{4}\right)(V-V').
$$
Average with probabilities $P_y(q),1-P_y(q)$ and add the following lower bound on the contribution from the changed probability
$$
 [P_s(q)-P_y(q)]\,\frac{3-th^2}{4}\,[K_s(q)^2-K_s(-q)^2].
$$
The checker verifies $P_s(q)-P_y(q)=q(y-s)[(2-tq^2)/(ys)-t]/4$ and
$V-V'=2(y-s)(1-tq^2)(\sqrt V+\sqrt{V'})/[D_y(u)D_s(u)]$.

In [lead lines 13–43](../q4y/verify.cpp), bound $h^2-V$ below at $h_{\rm lo}$, $y=\min(h_{\rm lo},y_{\rm hi})$. Along $y=h$ its derivative is nonnegative because $K_y(u)\le y$ and $\partial_y K_y(u)=2(1-tu^2)/D_y(u)^2\le1$ by $D_y(u)\ge27/16$. The temporary ability range starting at zero is used only for the upper posterior endpoint. When $h=y,\ V\le z^2$ throughout a box, expand $y^2-z^2=(y-w)(y+w)+w^2-z^2$. The sign of the lower coefficient selects the endpoint of $y-w$ before signed floor division. The probability shift is dropped if its lower gap vanishes. In the remaining case $h=w$, the second voter is unchanged and all difference terms involving $y-s$ vanish.

### Stopping, units and rounding

[The shared bounds](first_seven.md) use half magnitude $(\rho-1/2)/M$ at scale $2^{26}$. The unstopped continuation increases in abilities, decreases in scale, and its gain decreases in current magnitude by [posterior convexity](../early_two/README.md). In early_two/verify.cpp lines 16–35 and 94–117, future uses the upper abilities, lower scale and lower magnitudes, reversing all choices for missing. The nonnegative quotients floor or ceil, with the denominator rounding opposite the desired quotient. A copy has probability one and dummy dissent magnitude zero even at exactly equal input and ability. For a signed mixture $b+p(a-b)$, choose the adverse endpoint of $p$ and apply signed floor or ceiling to the product, including $a<b$.

* [q4y lines 45–89](../q4y/verify.cpp) and [t4y lines 7–50](../t4y/verify.cpp) separately mix votes two and three. An opening split leaves the favorite count $f=2$ after three. Agreement leaves $f=3$ after confirmation or $1$ after dissent. Fourth confirmation gives $(f+1,3-f)$, fourth dissent $(4-f,f)$. Skip zero-mass dissent when the lower confirmation probability is one.
* For the incumbent use the upper unstopped gain less [seven_deep lines 30–39](../seven_deep/verify.cpp), a lower bound on the future gains lost upon reaching quota. At decision the recursion charges all remaining unstopped gains once. At six without a decision it charges zero. A fourth confirmation ending in unanimity needs no tail. Otherwise all copy if its magnitude reaches both remaining leading abilities, since the last is no larger than their maximum.
* The rival gets zero further gain after fourth confirmation, since the output is at least $1/2$. After dissent the two-vote lower bound subtracts the upper stopping loss from [six_positions/bounds.cpp lines 30–49](../six_positions/bounds.cpp). From 2–2 nothing is lost through vote six. From 3–1 only reaching quota at vote five loses the sixth gain. The same routine in the direct opener comparison allows unanimity at four, charging both remaining gains there. Taking zero whenever the gain is unresolved is safe.
* The first tests compare the through-four lower difference with four times the tail difference, initially dropping the rival tail. Only when $y\ge w$ is a fallback used. Evaluate both through-four scores separately by unstopped monotonicity. For the lower score, round $x_{\rm lo}/4$ down but the input $x_{\rm lo}/2$ up. Reverse both for the upper score. This test uses half magnitude throughout.

All three traversals require strict success. Midpoints belong to both children, depth or node exhaustion and failed arithmetic checks abort, and the build drivers request signed-overflow trapping. These are computer-assisted exclusions.

## Evidence

The root and separate seven-voter gates passed. Run `.venv/bin/python3 -B n7/audit/q4_weakthird.py tmp/n7/independent_audit --archive-only` for [independent checks](q4_weakthird.py). Passed the algebra, 5,040-word rank scan, 25 archived source comparisons and freshly compiled probes against direct rational state likelihoods. All 144 opener examples checked the exchange and direct tests. The 198 high-second cases checked both through-four lower estimates and both tails. These included 36 third-vote split thresholds, 32 third-vote agreement thresholds, 21 at $J=w$ and 30 at $r=a$.

Removing `--archive-only` verified the three full01 transcripts against driver and log hashes, all 54 panel labels, visits, depths and accepted leaves. The 48 q4opener panels used 22,729,058 visits and 11,364,461 accepted leaves. The two t4y panels used 16,901,976 and 8,439,194. The four q4y panels used 112,226,592 and 56,068,548. These exclusions still require the separate copier, threshold, spacing, conditional-suffix, moment, convexity and continuation arguments.
