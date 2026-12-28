# Four weak voters, exchanges at position three

**Finding.** Both strict comparisons hold conditional on the interval certificates specified below. [The 60-list](../sixty/README.md#L13) uses them after independent strongest-position, opening and suffix exclusions. Normalize by $M=a_7$, $t=M^2$, calling abilities at most $1/2$ weak. Let $D(s,h)=2+ts(h-s)$, $K=(h+s)/D$, $P=(h+s)D/(4h)$. Signed $s$ takes either orientation of the input magnitude. At copying, confirmation has probability one and preserves magnitude. Dissent may use zero as its output since its mass vanishes.

## Exchanging second and third

[q4yz](../q4yz/README.md#L3) assumes $x\le1/2<z<y<1$ followed by $1,c,d,e$ with $c,d,e$ weak. Split at $U=K(x/2,y)$. Both arguments include equality.

**Active, $z\ge U$.** Set $j=x/(2y)$, $r=z/y$, $T=ty^2$. Then $j<1/2<r$, $K_T(j,1)\le r$, $K_T(j,r)\le r$. All second and third paths admit the active formulas. In $y$ units, let $J(a,b)$ be expected squared magnitude after $a,b$ from $j$. Prior squared bias $X$ gives

$$
H_b(X)=X+(b^2-X)(1-TX)^2/[4(1-TX)-T^2X(b^2-X)]
$$

by summing $P K^2$. The denominator is $D_T(\sqrt X,b)D_T(-\sqrt X,b)>0$ on actual inputs. The polynomial claim is

$$
64[J(r,1)-J(1,r)]/(1-r^2)\ge 4-T(2-T+(10-4T)j^2).
$$

[Checker](q4_middle.py) clears $H_b(K_T(\pm j,a)^2)$ before weighting by the first ballot. After exact division by $1-r^2$ and positive $r$, the residual has degrees $(17,6,18)$ in $(j^2,r^2,T)$. [Source](../six_midcopy/pair.py#L25) uses a shift then homogenization on $[0,1/4]\times[1/4,1]\times[0,1]$. We expand each axis directly as $(L+Hu)^i[d(1+u)]^{n-i}$ for $[L/d,H/d]$. All 2,250 positive integers match individually. The 144 zeros comprise 126 on $T=0$ plus 18 cancellations counted by [the sparse audit](high_four.md#L5). Continuity covers upper faces. The right side decreases to $3/2$.

[Shift](../q4yz/active.cpp#L6) thus starts with $y^2(1+r)F/32$ in $2(\rho-1/2)/[M(1-r)]$ units, $4F$ the right side. The two product secants agree identically, and differencing $DK=h+s$ by midpoint products gives the update secants. Fourth confirmation freezes all remaining observations. Fourth dissent leaves lead $-2i$ after second confirmation and zero otherwise, $i$ the third sign. Its weighted mass divided by magnitude is the previous mass times $D(-v,1)^2/4$. [Weighted continuation](../seven_first/high.cpp#L35) starts at index two. For $a=v/h\le1$, $4-a(2+a-a^2)^2=(1-a)^2(4+4a-a^3)\ge0$, so the ratio cannot increase. Probability slopes are bounded by $3/(4h)$ on activity. Crossing $v<h\le w$ shortens the active part by $(h-v)/(w-v)\le h/w$. Thus the propagated ratio bounds also hold at clipping. [Update](../six_front/verify.cpp#L39) includes confirmation slope one and dissent slope zero there.

**Copy, $z\le U$.** Here $y>3/4$, $z\le5/8$. Apply [last-pair sorting](../suffix/README.md#L7) if needed, then raise old $e$ to $d$. Subtract the score through $(x,y,1)$ in $(\rho-1/2)/M$ units. Old agreement gives no excess through four. Old split at magnitude $f$ adds at most $(z^2-f^2)_+/16$. For the rival apply the supporting line of $H_y$ at $X=x^2/4$ (now $T=t$) to both outputs of $z$. They are at most $7/16$. On $0\le B\le49/256$ put $s=tB,b=ty^2$. The numerator of $H_y''$ over the cubed denominator is

$$
2t[16-8b+b^3-(36-12b+3b^2)s+(24+3b)s^2-(5+4b)s^3].
$$

The bracket exceeds $8-39s-9s^3$ or equals it, hence is positive. Also $(z^2-X)(1-tX)/4\le H_z(X)-X\le(z^2-X)/4$ by denominator comparison. [Lines 8–10, 43–47](../q4yz/copy.cpp#L8) implement $H_y'(0)(z^2-X)(1-tX)/16$ rounded down. [Tail](../q4yz/copy.cpp#L13) uses only fourth dissent, omits fifth signs that decide the tally and reaches seven on sixth dissent for fourth lead zero, confirmation for lead $\pm2$. Rival drops the last nonnegative gain. This proves strict exchange for $d>e$ and strict exclusion in either order.

## Exchanging third and sixth

[q4zd](../q4zd/README.md#L3) assumes weak $x,y$, $e\le c\le1/2<z<d$, $d\ge8/13$. On opening agreement the lead is two and magnitude $u\le3/8$, including second copying. Split gives lead zero and $u\le1/4$. For either outcome the score through four in $4(\rho-1/2)/M$ units is $1+H_z(u^2)$. Its secant for $\delta=d-z$ is $4(1-tu^2)^3(d+z)/(D_d^*D_z^*)$ with $D_h^*$ the denominator of $H_h(u^2)$.

[Paths](../q4zd/verify.cpp#L52) use $m=1+j(1+i m_2)$. Omit unanimity and fourth confirmation with $m=2$ since the weak fifth then confirms and stops. After fifth sign $k$, omit $km=2$. Only sixth sign $-(1+km)$ reaches seven. [Fifth](../q4zd/verify.cpp#L33) clips both inputs at $c$ for probabilities. The clipped secant lies between zero and the input secant. Below both input lower endpoints both copy, justifying raising the probability denominator's lower endpoint. Confirmation restores the excess since the sixth voter can still observe.

[Sixth](../q4zd/verify.cpp#L11) clips at respective abilities $d,z$. The clipped secant lies between $-1$ and the input secant. Here $e\le z$ permits dropping confirmation excess. For $A=(1-v/d)_+, B=(1-w/z)_+$, the gain secant equals $(A+B)(zB-dA)/\delta+AB$, bounded below using $(zB-dA)/\delta\ge\min(0,-1-\dot v)$. Along the segment the derivative is $q^2-2(1+\dot v)q$ with $q$ between $A,B$. [Bound](../six_zd/verify.cpp#L29) clamps $1+\dot v_U$ to this interval to minimize the lower estimate. The raw interval supplies the upper bound before further products. Direct subtraction requires $d_L>z_U$. The same clipped formulas transfer at [t4zc](../t4zc/README.md#L81) because both later voters are weak. [r4middle](../r4middle/exchange.md#L24) correctly restores excess where that assumption fails.

## Assembly and verification

* Given [seven_fourinc](../seven_fourinc/README.md#L3) and the suffix exclusions, q4yz removes eight reversed words. For one remaining high voter, q4zd removes twelve $ij46$ words with rank 5 sixth. At $13a_6\le8M$ use [four-close](../four_close/README.md#L3), including equality. The independent 5,040-word filter leaves rows of 16, 8, 24 and 12. Of [six appended copier representatives](../six_positions/seven.md#L7) only 4563210 is missing, excluded [separately](../seven_thirdlow/copier.md).
* [Active](../q4yz/active.cpp#L52) uses $2^{24}$, $j,c,d,e\in[0,1/2]$, $y,r\in[1/2,1]$, enforcing $4jy\le1,2ry\ge1,r\ge K_T(j,1)$. [Copy](../q4yz/copy.cpp#L50) uses $2^{26}$ and intersects $z_U$ with $U_U$. [Third–sixth](../q4zd/verify.cpp#L78) uses $2^{26}$ and floors $8S/13$, propagating $z\le d,e\le c$. All take $t\in[0,1]$, shared midpoint children, strict positive acceptance and fatal depth, arithmetic and subdivision guards.
* Signed products use four corners, quotients the numerator sign and positive denominator. [Active primitives](../five_positions/fifth.cpp#L8) use signed floor and ceiling. [Other primitives](../six_positions/bounds.cpp#L9) use [directed endpoints](../early_two/verify.cpp#L16), including $v=h$. Copy gains have denominator $4h$, rescaled by four for q4zd. Overflow assurance also requires successful trapped builds of [q4yz](../q4yz/run.sh#L10) and [q4zd](../q4zd/run.sh#L10).

Run from the project root. The first check passed 30 identities, the coefficient comparison and the rank filter. The second requires both independent central receipts. Neither check duplicates the interval traversals.

    .venv/bin/python3 -B n7/audit/q4_middle.py
    .venv/bin/python3 -B n7/audit/q4_middle.py --replay tmp/n7/independent_audit/full01
