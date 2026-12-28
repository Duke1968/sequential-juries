# Eight exclusions for small opening abilities

Use units of $p=a_6$ and put $t=p^2$, $C=a_7/p$, $h=a_5/p$, $r=a_4/p$, $l=a_3/p$. Write the seven abilities in voting order as
$$
 (x,y,z,C,b,d,e),\qquad M=\max(x,y).
$$
Sort the last two voters without loss by [suffix dominance](../suffix/README.md), so $d>e$.

**Theorem.** For $13/8\le C\le7/4$ each row gives a strict loss to the score of ADO through its first five ballots. Columns in a row are simultaneous hypotheses.

| Case | Opening | Remaining conditions | Accepted boxes |
|---|---|---|---:|
| Triple | $\max(M,z)\le5/8$ | none | 319 |
| Third | $M\le7/16,\ z=1$ | $\max(b,d,e)\ge C/2$ | 1,378 |
| Low | $M\le15/32,\ z\ge5/8$ | $b=1$ | 1,204 |
| High | $M\le5/8,\ z\ge5/8$ | $b=1,\ t\ge1/5$ | 1,673 |
| Sharp | $M\le3/4,\ z\ge19/20$ | $b=1,\ d\ge4/5,\ t\ge3/10$ | 8,562 |
| Stopped | $M\le5/8,\ z\ge9/10$ | $b=1,\ d\ge7/10,\ t\le1/5$ | 35,847 |
| Outside | $M\le15/32,\ z=1$ | $8C<4+2h+17r$ | 10,051 |
| Asymmetric | $\min(x,y)\le3/8,\ M\le7/10,\ z\ge9/10$ | $b=1,\ d\ge7/10$ | 10,262 |

In particular High and Stopped together apply to all scales when $z\ge9/10$, $b=1$, $d\ge7/10$, $M\le5/8$. The proof is computer-assisted.

## 1. Common estimates

Use $W=4C[(\rho-1/2)/p-C/4]$. After each ballot the favorite has the same sign as that ballot. Thus one may sum gains in posterior accuracy until a majority. Ignoring stopping gives an upper bound and counting just five ballots of ADO gives a lower bound.

For signed input $u$ toward the new ballot and ability $w>|u|$, write
$$
 D(u,w)=2+tu(w-u),\quad K(u,w)=\frac{w+u}{D(u,w)},\quad
 P(u,w)=\frac{(w+u)D(u,w)}{4w},\qquad g(w,v)=\frac{(w-v)_+^2}{4w}.
$$
Here $g$ is the gain in expected half magnitude at prior magnitude $v$. If $v\ge w$, confirmation has mass one and leaves $v$ unchanged. Put $g(0,v)=0$ and use zero magnitude for an impossible dissent.

Bound the input by boxes for $(h,r,l,C,t)$ with lower endpoints $(h_0,r_0,l_0,c,s)$ and upper endpoints $(H,R,L,C_1,t_1)$. For the lower comparison use the [existing estimates](../small_open/pair.md#2-bounds-implemented-in-the-certificate) on the order $(r,h,1,C,l)$. The routine **basis** bounds the second moment before $C$ at lower abilities and upper scale. **extra** counts only fifth-ballot gains after dissent at $C$. Such a history is always live. Both functions are shared with the [earlier certificate](../small_open/pair.cpp).

For the unrestricted upper bound increase voter abilities other than $C$ to any simultaneous caps and lower $t$ to $s$ by [convexity and scale monotonicity](../third/README.md). For each fixed suffix $T$ let $G(v,T)$ be its unrestricted gain in half magnitude. This convex, nonincreasing function vanishes for $v\ge1$. Immediately before $C$ with magnitude $v$, the conditional score is
$$
 v^2+\sum_{\sigma=\pm1} D(\sigma v,C)^2\,k_\sigma G(k_\sigma,T),
 \qquad k_\sigma=K(\sigma v,C).
$$
Take $D(v,C_1)$ and $D(-v,c)$ as upper factors. Put $j=K(\sigma v,c)\le k_\sigma$. The chord from $(j,G(j,T))$ to $(1,0)$ gives
$$
 k_\sigma G(k_\sigma,T)\le
 \begin{cases}
 jG(j,T), &j\ge1/2,\\
 G(j,T)/(4(1-j)), &j<1/2 .
 \end{cases}
$$
This uses the maximum of $k(1-k)$ for $j\le k\le1$. Above one the gain vanishes. **tail** uses the decreasing gain, rounding posterior magnitudes down. **upper3** rounds each magnitude after the first three voters up, since the entire remaining unrestricted value increases with the magnitude. The scale $s$ is fixed for these bounds. Each two-branch average chooses the endpoint probability favoring the larger upper value.

## 2. Assigning the caps

1. In Triple the unit voter must be in the suffix. Assign $H,R$ independently to the first three or the suffix. Every unassigned slot has cap $L$. Truncate opening caps at $5/8$. Try every distinct opening permutation and the three suffix assignments with descending final pair.
2. In Third, $h$ is in the suffix. The two openings are bounded by $\min(7/16,R)$ and the three suffix abilities in decreasing order by $H,R,L$.
3. For the remaining rows use $m$ for the opening bound, $X=\min(m,R)$ and $Y=\min(m,L)$. The following caps list $(x,y,z,d,e)$, with $b=1$:
$$
 (Y,Y,H,R,L),\quad(X,Y,H,L,L),\quad(Y,X,H,L,L),
 \quad(Y,Y,R,H,L),\quad(Y,Y,L,H,R).
$$
Indeed $z>M$ and $d>e$. If $z=h$, $r$ is at $d,x$ or $y$. Otherwise $h=d$ and $r$ is at $z$ or $e$. In Sharp and Stopped both $z,d>M$, removing the second and third cases. Discard assignments whose third cap is below the required minimum.

## 3. The decisive fifth ballot

For Asymmetric no deduction is needed. Since $z,d>M$ the last paragraph of §2 gives the same three assignments as in Stopped. Use both orientations of the caps $\min(3/8,L),\min(7/10,L)$ for the first two voters. Enforce $H\ge9/10$ and $R\ge7/10$. For Outside, use §4 separately.

Suppose the first three votes agree, $C$ dissents, and the unit voter then dissents from $C$. The verdict is settled. Both subsequent gains in the unrestricted calculation must be deducted on this event. Make this deduction at the actual abilities before applying the unrestricted upper bound.

In Sharp the three-vote unanimity probability is at least $1/4$. The resulting magnitude $u$ lies in $[19/40,25/32]$ by the confirmation bound $K(v,w)\le(v+w)/2$. Since $3/10\le t<19/50$, direct substitution at endpoints gives
$$
 D(-u,C)>1.24,\quad C-u>.84,\quad
 .55<K(-u,C)<.80 .
$$
At the unit vote the dissent probability exceeds $.072$ and its magnitude is less than $.27$. In the latter bound use $K(-.55,1)$ at $t=.38$. Thus the omitted sixth gain in $W$ is at least
$$
 \frac14\cdot .84\cdot1.24\cdot .072\cdot\frac{(.8-.27)^2}{4\cdot .8}>1/640.
$$
All decimals denote rationals. This explains the addition to the lower side in Sharp.

In Stopped first raise **only** the terminal ability to its assigned cap $E$. The stopped score increases weakly because only the final observation gain changes. Use this same raised value in the deduction. Let $z_0,d_0$ be the box lower bounds on $z,d$, tightened by $9/10,7/10$, and $D_1$ the upper bound on $d$. Split $\min(x,y)$ at $1/2,19/32$, covering both orientations. Clip the smaller opening cap at the upper split endpoint. Write $X_0$ for the lower endpoint.

The routine **omission** bounds the weighted gain as follows. Subscripts denote scale.
$$
 A=K_{t_1}(X_0/2,X_0),\quad B=K_{t_1}(A,z_0),\quad U=K_s(K_s(5/16,5/8),1).
$$
When $X_0=0$ use zero deduction. Otherwise the unanimity mass is at least $P_s(X_0/2,5/8)P_s(A,1)$ and the resulting magnitude lies in $[B,U]$. The scaled dissent weight at $C$ is at least $(c-U)D_{t_1}(-U,C_1)$. Put
$$
 j=K_s(-U,c),\quad J=K_{t_1}(-B,C_1),\quad
 V=K_s(-J,1),\quad v=K_{t_1}(-j,1).
$$
If $J\ge1$, use no deduction. Otherwise multiply the two lower bounds above by
$$
 [1-P_{t_1}(J,1)]\left[
 g(d_0,v)+(1-P_{t_1}(v,d_0))g(E,K_{t_1}(-V,D_1))\right].
$$
The bracket keeps the sixth gain and the seventh gain after a sixth dissent. These bounds use monotonicity of confirmation probability in the incoming magnitude and scale, its decrease in the ability, and the opposite signs for the dissent magnitude in its incoming magnitude and ability. All posterior estimates follow by differentiation on the informative range, with copying handled separately.

## 4. A lower bound outside the uniform tie region

The last row uses $8C<4+2h+17r$. This implies $h>(8C-4)/19\ge9/19>15/32$. Thus the largest unused voter has ability $h$ and the caps of Third apply with $15/32$ in place of $7/16$. Enforce $r_0\ge(8c-4-2H)/17$ and $C_1\le(4+2H+17R)/8$ with outward rounding. This argument does not need the ordered opening theorem.

## 5. The additional inequality for uniform ties

Here the ordered opening $x<y,1,C$ is a hypothesis. Fix $8C\ge4+2h+17r$ and put $\delta=h-r$. The [proof for the upper range](../weakfive/joint.md) applies with two changes.

* In its small-gap case use $t\le64/169$ in the second-coordinate derivative bound. This gives a slope above $.129$. For $\delta\le r/16$, the increase exceeds $.129(h^2-r^2)\ge .129\cdot33\delta^2>\delta^2$, covering the entire possible gain after the opening.
* For $\delta>r/16$, if $h\le i=(C-1/2-3r/8)/2$, all unused voters copy for $y\le r$. Otherwise use the same unrestricted upper sequence $r,r,1,C,h,r,r$ as in the upper range. The **anytime** bound in §1 covers $k<1/2$ and keeps both signs, so the older restriction $C\ge1+u$ is unnecessary.

For the second case, $r\le10/19$. **compare** covers boxes $r\in[q,R]$, $h\in[b,H]$, $t\in[s,T]$ starting on $[0,10/19]\times[0,1]\times[0,64/169]$. Tighten
$$
 b\gets\max(b,17q/16,9/16-3R/16),\quad
 c=\max(13/8,(4+2b+17q)/8),\quad
 T\gets\min(T,1/c^2).
$$
The $9/16$ term uses $h>i$. Discard empty intervals or $c>7/4$. Compare the lower moment of $q,b,1$ at $T$ against the upper estimate from §1 with caps $R,R,1$ and $H,R,R$ at scale $s$, for all $C\in[c,7/4]$. All 1,353 boxes pass, at depth at most 20, using weights $(2,1,1)$. This proves the extra inequality used for sufficiency. The [necessity construction](../weakfive/joint.md#4-sharpness-and-the-two-projections) remains valid throughout this range.

## 6. Verification

Run **sh n7/small_close/run.sh**. The [verifier](verify.cpp) uses integer intervals with denominator $2^{24}$, outward rounding and overflow traps. Start with $0\le l\le r\le h\le1$, $13/8\le C\le7/4$, $0\le t\le64/169$. Apply the row hypotheses on rank and scale, tighten by $t\le1/c^2$ and in Third by $2h\ge C$. Split unresolved boxes by largest weighted width using $(6,6,4,5,4)$ in the order $(h,r,l,C,t)$. Both halves include the midpoint. A depth, size or arithmetic failure prevents success. The minimum accepted slack in Stopped is one integer unit. Separate [full-order diagnostics](check.py) use the exact ADO truncation, with state-likelihood comparisons for the closest rivals.

