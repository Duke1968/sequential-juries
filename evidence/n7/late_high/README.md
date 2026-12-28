# A high sixth voter with the strongest third

**Claim.** Normalize by $M=a_7$ and write $t=M^2$. A seven-informative optimum cannot have the form
$$
 A=(x,y,1,w,c,d,e),\qquad x,c,e\le1/2<y,w,d.
$$
Thus if exactly three are weak and the strongest is third, the sixth must be weak in a seven-informative optimum. Indeed the [high-second theorem](../high_second/README.md) gives $y,w>1/2$. A high sixth voter would exhaust all three other high abilities. With a copier use the [six-list representatives](../six_positions/seven.md).

## Direct tests

Use $15e\le7c+8d$ by [spacing](../suffix_all/README.md) and $\max(y,w,d)>2/3$ by the [ratio theorem](../third_halves/README.md).

The [direct calculation](direct.cpp) applies the [weak-opening direct test](../third_pair/README.md#remaining-boxes) to two products. The first takes $w\in[1/2,13/16]$. The second takes $w\in[13/16,7/8]$ and $c\le1/64$. Use the closed ranges above for other coordinates. For the incumbent only, raise the seventh ability to its upper endpoint capped at $d$ and subtract a lower bound on unused gains from the unstopped upper bound. Compare to stopped lower bounds through four or six for fixed rival prefixes. Bisect a longest weighted side with weights $4,6,8,3,4,1,1$ in $x,y,w,c,d,e,t$. The products took 24,226,321 and 1,866,255 visits at depths 45 and 29.

## Remaining region

Here $w\ge13/16$. Use two fixed rivals
$$
 B=(x,y,w,1,c,d,e),\qquad D=(d,y,w,1,c,x,e).
$$
Through four means choosing the posterior favorite if still undecided. Votes two through four use active formulas, including equality by continuity. In $A$ the opening leaves at most $5/8$ and third confirmation at most $13/16$. In both rivals the second voter has $y\ge1/2$, so a first magnitude up to $1/2$ leaves at most $3/4$ before $w$. At $w\ge7/8$ we may replace any $c<1/64$ by $1/64$ throughout. Fourth dissent leaves at least $1/32$ on $A$ and $1/16$ on either rival. Thus voter five always copies in this case. The replacement relaxes spacing.

### Exchanging votes three and four

Use units $4(\rho-1/2)/M$. On $A$ let $X$ be the squared magnitude after two votes. Then
$$
 X\le V=(y+x/2)^2/4,\qquad \mathbb E X\le E=(3x^2+4y^2)/16.
$$
Use [the second-moment formula](../u3weak/README.md#a-polynomial-bound-through-four) and [the conditional exchange identity](../seven_twohigh/exchange.md). With $H_1$ the strongest voter's output second moment and $L$ the divided difference in squared ability, the through-four gain of $B$ divided by $1-w$ is the expectation of
$$
 1-H_1(X)/w-(1+w)L.
$$
For $u=tX$ the denominator $(2-u)^2-tu h^2$ for ability $h\le1$ is at least $(1-u)(4-u)$. Consequently
$$
 H_1(X)\le X+(1-X)(1-u)/(4-u)\le(1+3X-3u(1-X)/4)/4,\qquad
 L\le4(1-u)/(4-u)^2\le(1-u/2)/4 .
$$
The final two slacks are $3u^2(1-X)/(16(4-u))$ and $u^2(10-u)/(8(4-u)^2)$. Replacing $X$ by $V$ in $1-X$, then bounding the expectation using $E$, gives
$$
 \ell=\frac14\left(3-w-\frac{1+(3-J)E}{w}\right),\qquad
 J=t\left(\frac{3(1-V)}4+\frac{w(1+w)}2\right)
$$
as a lower bound. Here $3-J>0$ and $4\partial_w\ell=(1+(3-3t(1-V)/4)E)/w^2-1+tE/2\ge0$. Use the left endpoint of $w$ even if its interval is subsequently extended to 1.

### Raising the first ability

Changing $x$ to $d$ on $B$ increases the squared opening posterior in [increasing convex order](../u3weak/README.md#a-polynomial-bound-through-four) since $d/2\le y$. With $m_s=(12-4ts^2+t^2s^4)/16$, the function $H_w(X)-m_w X$ is increasing and convex. Thus the expected third squared posterior increases by at least $m_w$ times the rise in the mean after two, itself at least $m_y(d^2-x^2)/4$. The strongest acts fourth, so the through-four score is one plus the expected third squared posterior. The gains over $A$ through four are therefore at least
$$
 (1-w)\ell\quad\text{for } B,\qquad (1-w)\ell+(d^2-x^2)m\quad\text{for }D,\qquad m=m_y m_w/4.
$$

### Three remaining votes

The [interval calculation](verify.cpp) uses [the stopped recursion with derivatives](../u3weak/README.md#remaining-gains-and-clipping) for the remaining gain $T$. Freeze lower endpoints of $\ell,m$ on each box. The lower comparison function $F$ adds $T_B-T_A$ or $T_D-T_A$ to the corresponding bound above. When $x_L<1/64$ the second comparison retains only the gain at five on $D$. Otherwise it includes a possible seventh gain even if $x$ copies. At midpoint $p$ rounded down accept if
$$
 \underline F(p)+\sum_i\inf\{[\partial_iF](\mathcal B)(\mathcal B_i-p_i)\}>0 .
$$
For the square terms use exact secants $x+p_x,d+p_d$. Thresholds use the hull of one-sided derivatives. When $w_U\ge31/32$ extend $w$ to 1 in a separate test and require a positive lower endpoint for $\ell+\partial_wT_A-\partial_wT_B$. Integrating from $w$ to 1 proves strict improvement because $T_A=T_B$ at 1.

## Reproduction

Run `sh n7/late_high/run.sh` at the project root. The [joint likelihood check](check.py) covers 360 profiles and 1,440 continuations. All proof inequalities use outward rounding at scale $2^{26}$ with signed overflow trapping.

Use 16 closed products. The four bits of the index from high to low select upper (1) or lower (0) ranges for $x,w,y,d$ with cuts at $1/4,7/8,3/4,3/4$. Use $c\in[1/64,1/2]$, $e\in[0,1/2]$ and $t\in[0,1]$. Enforce the spacing cap. From depth seven try the centered and derivative tests. On product 11 try the direct test first from depth 16. Split with weights $5,6,10,2,8,6,2$ in $x,y,w,t,c,d,e$. From depth ten use the largest interval loss from the first positive midpoint that failed when available. All splits share endpoints.

The 16 products required 30,314,884 visits, reaching depth 53. Product 11 originally reached a depth guard. The direct test covers the unresolved box strictly. The final traversal checks the entire product. Run `python3 -B n7/late_high/ranks.py --list` to list the 114 representatives.
