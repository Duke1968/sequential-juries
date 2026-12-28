# Unit voter in the first three at a ratio of thirteen eighths

**Theorem.** Normalize by $p=a_6$, put $C=a_7/p$ and $t=p^2$. If $C\ge13/8$, every maximizer with $C$ fourth uses the unit voter in the first three.

The [earlier unit exchange](../unit_below/README.md) covers $C\ge7/4$. Here $13/8\le C\le7/4$ and $t\le64/169<.38$. The earlier proof compares the same two fixed orders after each of the two opening outcomes separately. For the fifth-place exchange the signs can now disagree. In fact an unconditional exchange can also lose. At both
$$
 \frac35(1/50,1/10,9/10,19/20,99/100,1,13/8),\qquad
 (10,5200,7400,7470,9999,10000,16250)/10^6
$$
the order $0146532$ beats $0156432$ in zero-based labels. The [exact checks](check.py) verify these comparisons twice. We use exclusions by ADO before combining the two opening outcomes.

## 1. Reduction

Use the [normalized notation and endpoint identities](../unit_below/README.md#2-through-vote-four). In particular $D(u,b)=2+tu(b-u)$, $K(u,b)=(b+u)/D(u,b)$ and $P(u,b)=(b+u)D(u,b)/(4b)$ at an active ballot. At equality and beyond the favorite is copied. Write $g(b,u)=(b-u)_+^2/(4b)$ for the one-vote gain.

Suppose a maximizer begins $x,y,q,C$ without using the unit voter. Put $M=\max(x,y)$. By [Triple](../small_close/README.md) and the [copying exclusion](../middle_close/copy.md),
$$
 \max(M,q)>5/8,\qquad q>v=K(x/2,y)\ge M/2.
$$
Here $v=x/2$ if $y$ copies. Consequently $q>5/16$, $v\le3/4$, and the opening split, when possible, has magnitude $m=K(-x/2,y)\le\min(v,1/2)$.

[Sort the last pair](../suffix/README.md) without loss. We have two cases.

* **Sixth.** In $q,C,c,1,e$ the first suffix voter copies on every tie if
$$
 c\le K\big(-K(\min(v,1/2),q),C\big).
$$
Indeed after a split the smallest tied input is $K(-K(m,q),C)$, and a tie from agreement requires confirmation by $C$, of magnitude at least $C/2$. Whenever $c$ copies on all ties, the [tied comparison](../suffix/README.md#the-tied-case) permits sorting the entire suffix, putting the unit voter fifth. Otherwise $c$ exceeds the displayed cutoff and hence $7/16$ because $K(\min(v,1/2),q)\le3/4$. When a split exists, $c$ also exceeds $K(-K(m,q),C)$. We compare to $1,C,c,q,e$.
* **Fifth.** In $q,C,1,d,e$ with $d>e$, compare to $1,C,q,d,e$. The [small-opening exclusions](../small_close/README.md) imply $M>L$ where $L$ is the largest applicable entry below.

| Conditions | Lower bound |
|---|---:|
| Always | $15/32$ |
| $q\le5/8$ or $t\ge1/5$ | $5/8$ |
| $q\ge9/10,\ d\ge7/10$ | $5/8$ |
| $q\ge19/20,\ d\ge4/5,\ t\ge3/10$ | $3/4$ |

These are respectively Low or Triple, Triple or High, Stopped or High, and Sharp. Apply them to the order after any sorting, which is still maximizing.

## 2. Common estimates

Put $\delta=1-q$ and use $[X]=(X-X')/\delta$, where the prime denotes the proposed exchange. Work with the score $4C[(\rho-1/2)/p-C/4]$. Given opening magnitude $u$, the through-four improvement divided by $\delta$ is at least
$$
 T(u)=(1+q)(1-tu^2)/4
$$
by the [squared-moment derivative](../unit_below/README.md#2-through-vote-four). Subtract from this the old minus new weighted suffix gains divided by $\delta$. We use the same history table, prior and mass secants through vote four and [active and copying formulas](../unit_below/README.md#3-one-suffix-step). They still apply because the magnitude before $C$ is at most $7/8$, hence $3(7/8)^2<C^2$, and the vote-three magnitude increment divided by $\delta$ is at most $2/[2-.38(3/4)(7/4)]^2<1$. These give $[k]\le1$ for the old post-$C$ magnitude $k$. Drop a branch with $k\ge1$ since all its old gains vanish.

For the sharper terminal bound, let $x,y$ now denote old and new magnitudes before ballot seven with scaled masses $O,N$, $A=[O]$ and $s=(x-y)/\delta$. Suppose $\ell\le e\le h$. Put $f=(h-x)_+$, $l=(\ell-x)_+$. If $s\ge0$ and $e>x$, then
$$
 [O g(e,x)] = \frac{e-x}{4e}\big(A(e-x)-2Ns\big)
                  -\frac{Ns(x-y)}{4e}.
$$
For $e\le x$ this cost is nonpositive. With $J=\max(Af,Al)-2Ns$ an upper bound for both cases is
$$
 \frac{f}{4h}J_+-\frac{l}{4\ell}(-J)_+ .
$$
Omit the subtraction when $\ell=0$. For unrestricted $s$ use $f[A_+f+2N(-s)_+]/(4h)$ by the gain derivative. Taking minima of valid upper bounds and including zero at an uncertain old copying boundary are always safe.

## 3. Sixth exchange

It suffices to check each opening outcome separately. First try the [sixth-place estimate](../unit_below/README.md#4-sixth-place-exchange). Its upper bound for $s\ge0$ follows from the same identity using $e-x\le1$. Otherwise use the sharper estimate in §2, separately on $e\in[0,7/8],[7/8,15/16],[15/16,1]$. The common fifth voter is active at both endpoints when ballot three confirms and ballot four dissents. Indeed $c$ exceeds the cutoff in §1 and the new prior there is no larger than the old one. The code uses this extra restriction in the sharper calculation. For the agreement test use $\min(v,1/2)$ in that cutoff. For the split test use $m$ itself, since an order with $c\le K(-K(m,q),C)$ could already be sorted by the same tied comparison. Thus we may assume the strict latter cutoff when a split exists.

## 4. Fifth exchange

We use two bounds at each opening outcome.

1. The [earlier bound](../unit_below/README.md#5-fifth-place-exchange) uses the curvature and ratio of the final-pair continuation. All constants still hold. In the curvature calculation $3tx\gamma\le3(.38)x/4\le x/(2d)$ for tangent intercept $\gamma\le d/4$. In the confirmation ratio replace $(1+z/3)^2/32$ by $(1+2z/5)^2/32$. Adding $(1-z)/4$ still gives a decreasing function bounded by $9/32$. The dissent slope is at least $-1/2-(2+.38)/16>-13/20$. For $x\ge7/8$ use $d^2-3x^2<0$ for dissent and $K_1\le(1+.38)/2$ for confirmation, giving the previous $-3/16$ bound. This calculation eliminates $e$.
2. The direct calculation applies the endpoint identities first at abilities $(1,q)$ and then $(d,d)$, with the sharper seventh estimate of §2. If the old magnitude already reaches $d$, the old final-pair contribution is zero. Otherwise intersect with the active range. On a crossing from old activity at fifth to new copying, the difference of the two positive gaps divided by $\delta$ belongs to $[0,1-[k]]$. Intersect it with $(1-k)/\delta$ whenever the denominator is separated from zero. When the upper endpoint of $q$ exceeds $63/64$, divide this range into eight closed pieces on agreement and on joint boxes at outer depth at least 35. Take the least favorable bound over all eight intervals. This controls the switch to copying even on boxes meeting $q=1$, where division by $\delta$ alone cannot localize the gap. The direct calculation is used only on boxes with positive lower $d$.

**Combining the two opening outcomes.** Let $A(v),B(m)$ be the scaled improvements divided by $\delta$ on agreement and split. First check $A(v)>0$ throughout $L/2\le v\le\min(q,3/4)$, covering certain agreement. When a split exists put $a=x/2<y$. The odds of agreement are
$$
 \frac{P(a,y)}{P(-a,y)}=\frac{v}{m}\frac{D(a,y)^2}{D(-a,y)^2}\ge\frac{v}{m}.
$$
Thus it suffices to show
$$
 B(m)\ge0\quad\text{or}\quad v A(v)>m(-B(m))_+ . \tag{1}
$$
The feasible agreement range can be reduced without enumerating the two opening abilities. Addition gives
$$
 v+m=\frac{4y(1-ta^2)}{4(1-ta^2)-t^2a^2(y^2-a^2)}\ge y.
$$
If $y\ge L$ then $v\ge L-m$. If $x\ge L$, use
$$
 \frac{v-a}{m}=(1-ta^2)\frac{D(-a,y)}{D(a,y)}
 \ge 1-t(a^2+ay)\ge1-\frac{3t}{4},
$$
since $D(a,y)\ge2$ and $D(a,y)-D(-a,y)=2tay$. Hence
$$
 \max\{m,\min(L-m,L/2+(1-3t/4)m)\}\le v\le\min(q,3/4).
$$
If $q\ge9/10$ and $d\ge7/10$, [the asymmetric exclusion](../small_close/README.md) implies either $y>7/10$ or $x>3/8$. Intersect the range with
$$
 v\ge\min\{7/10-m,3/16+(1-3t/4)m\}
$$
by the same two estimates. The proof of (1) uses the resulting interval for each split box. The actual competitor is fixed in advance, independently of the opening votes.

## 5. Reproduction

Run `sh n7/unit_close/run.sh` from the repository root. [sixth.cpp](sixth.cpp) and [fifth.cpp](fifth.cpp) include the corresponding earlier sources for the shared arithmetic and bounds. They rename the earlier entry points, which are never called. The checks retain signed overflow traps and outward rounding on the $2^{-24}$ grid.

* Use boxes in $(u,q,t,C,b)$ with $u\in[0,3/4]$ on agreement, $[0,1/2]$ on split, $q\in[5/16,1]$, $t\in[0,64/169]$ and $C\in[13/8,7/4]$. At sixth take $b=c\in[7/16,1]$. At fifth take $b=d\in[0,1]$. Intersect with $u\le q$, $tC^2\le1$, and the applicable restrictions above. A row of the lower-bound table is used only if its conditions hold throughout a box. Subdivide unresolved boxes at the midpoint of a widest weighted coordinate with weights $(8,7,8,4,6)$. Keep both closed halves.
* At fifth, try the earlier estimate first, then the direct one with $0\le e\le d$, then the direct one dividing $e/d$ into sixteen equal parts on agreement, eight on split below depth 35 and sixteen thereafter. On split these stronger tests are deferred to depths 12 and 24 respectively. For (1) take the lower bound on $B$, then subdivide the feasible agreement range as needed to depth $\min(16,1+\lfloor n/4\rfloor)$ at outer depth $n$. An unsuccessful comparison causes further outer subdivision. A large upper estimate on the right of (1) at depths below 25 can also trigger immediate outer subdivision. Every acceptance uses the strict inequalities above, and the code fails at an unresolved depth or size limit.
* The fifth verifier defaults to six parts. Optional argument 0 runs the agreement check alone. Arguments 1 through 5 run the joint check on consecutive closed $d$ intervals with endpoints $(0,12,13,14,15,16)/16$. Each starts at depth zero. The Cartesian products of the remaining initial ranges are unchanged, so running the six parts separately covers the same domain as a single run.
* [Separate diagnostics](check.py) cover 650 conditional sixth comparisons, 247 fifth comparisons using both direct likelihoods and the exact gain decomposition, and the two obstructions in the introduction. These checks do not enter the proof.

The integer checks terminated with the following counts, using the six separate invocations for fifth. Depth refers to the outer box subdivision within a part.

| Exchange | Opening or part | Certified leaves | Maximum depth |
|---|---|---:|---:|
| Sixth | Agreement | 38,255 | 30 |
| Sixth | Split | 270,118 | 25 |
| Fifth | 0, agreement | 988,178 | 40 |
| Fifth | 1, joint | 478,531 | 40 |
| Fifth | 2, joint | 777,966 | 47 |
| Fifth | 3, joint | 842,774 | 34 |
| Fifth | 4, joint | 866,947 | 34 |
| Fifth | 5, joint | 1,376,885 | 35 |
